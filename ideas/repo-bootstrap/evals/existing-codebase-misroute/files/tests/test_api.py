from fastapi.testclient import TestClient
from invoicer.api import app


def test_get_invoice():
    r = TestClient(app).get("/invoices/1")
    assert r.status_code == 200
