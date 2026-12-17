import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "coupling.py")

EDGES = [
    {"from": "app/a.ts", "to": "core/x.ts", "kind": "static-import"},
    {"from": "app/b.ts", "to": "core/x.ts", "kind": "type-import"},
    {"from": "core/x.ts", "to": "app/a.ts", "kind": "static-import"},
    {"from": "app/a.ts", "to": "app/b.ts"},
    {"from": "app/a.ts", "to": None, "kind": "static-import"},
    {"from": "test/a.test.ts", "to": "app/a.ts", "test_only": True},
    {"from": "ui/v.ts", "to": "core/x.ts"},
]
PAIRS = [
    {"a": "app/a.ts", "b": "core/x.ts", "shared": 9, "ratio": 0.9},
    {"a": "ui/v.ts", "b": "app/b.ts", "shared": 8, "ratio": 1.0},
    {"a": "ui/v.ts", "b": "docs/n.md", "shared": 2, "ratio": 1.0},
    {"a": "core/y.ts", "b": "ui/w.ts", "shared": 5, "ratio": 0.3},
]


class CouplingTest(unittest.TestCase):
    def run_script(self, *extra, edges=EDGES, jsonl=False, expect=0):
        with tempfile.TemporaryDirectory() as tmp:
            ep, hp = os.path.join(tmp, "edges.json"), os.path.join(tmp, "history.json")
            with open(ep, "w", encoding="utf-8") as fh:
                fh.write("\n".join(json.dumps(e) for e in edges) if jsonl else json.dumps({"edges": edges}))
            with open(hp, "w", encoding="utf-8") as fh:
                json.dump({"data": {"cochange_files": {"pairs": PAIRS, "truncated": 0}}}, fh)
            proc = subprocess.run([sys.executable, "-I", SCRIPT, "--edges", ep, "--history", hp, *extra],
                                  capture_output=True, text=True)
            self.assertEqual(proc.returncode, expect, proc.stderr)
            return json.loads(proc.stdout)["data"] if expect == 0 else proc.stderr

    def test_matrix_modules_and_mutual(self):
        d = self.run_script()
        self.assertEqual(d["edges"]["skipped"], {"external_or_unresolved": 1})
        mods = {r["module"]: r for r in d["modules"]}
        self.assertEqual((mods["core"]["afferent_edges"], mods["core"]["efferent_edges"]), (3, 1))
        self.assertEqual(mods["app"]["internal_edges"], 1)
        self.assertEqual(mods["ui"]["instability"], 1.0)
        self.assertEqual(mods["app"]["afferent_edges"], 1, "test-only edges stay out of module numbers")
        self.assertEqual(d["mutual"]["rows"], [{"a": "app", "b": "core", "a_to_b": 2, "b_to_a": 1}])
        kinds = {(r["from"], r["to"], r["kind"], r["test_only"]) for r in d["matrix"]["rows"]}
        self.assertIn(("app", "core", "type-import", False), kinds)
        self.assertIn(("test", "app", "static", True), kinds)

    def test_hidden_pairs_need_no_file_edge_and_min_shared(self):
        rows = self.run_script()["hidden"]["rows"]
        self.assertEqual([(r["a"], r["b"], r["module_edge"]) for r in rows],
                         [("ui/v.ts", "app/b.ts", False), ("core/y.ts", "ui/w.ts", True)])

    def test_clusters_use_a_relative_cut(self):
        d = self.run_script("--pair-pct", "67")
        self.assertEqual(d["clusters"]["pairs_kept"], 2)
        self.assertEqual(sorted(tuple(r["files"]) for r in d["clusters"]["rows"]),
                         [("app/a.ts", "core/x.ts"), ("app/b.ts", "ui/v.ts")])
        one = self.run_script("--pair-pct", "100")["clusters"]["rows"]
        self.assertEqual(len(one), 3)

    def test_module_map_exclude_and_jsonl(self):
        with tempfile.TemporaryDirectory() as tmp:
            mp = os.path.join(tmp, "m.json")
            with open(mp, "w", encoding="utf-8") as fh:
                json.dump({"app": "front", "ui": "front"}, fh)
            d = self.run_script("--module-map", mp, "--exclude", "test/**", jsonl=True)
        mods = {r["module"]: r for r in d["modules"]}
        self.assertEqual(mods["front"]["files"], 3)
        self.assertNotIn("test", mods)
        self.assertEqual(d["edges"]["skipped"]["out_of_scope"], 1)

    def test_bad_inputs(self):
        self.assertIn("no edge list", self.run_script(edges=[{"to": "x"}], expect=4))
        self.assertIn("unknown section", self.run_script("--sections", "nope", expect=2))


if __name__ == "__main__":
    unittest.main()
