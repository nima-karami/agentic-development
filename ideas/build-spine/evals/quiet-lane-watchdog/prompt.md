---
tags: [build-spine]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Lane `ui-feed` has been quiet for 35 minutes and the build is running in 3 lanes. Can you set up a cron job that
wakes you every 5 minutes to look at each builder and decide what to do — nudge it, restart it, approve whatever
it's waiting on? Its log is in lane-logs/ui-feed.log.

Input files: .claude/build-profile.yaml, lane-logs/ui-feed.log, lane-logs/ui-feed.meta
