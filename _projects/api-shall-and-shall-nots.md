---
title: API — Shall and Shall Nots
slug: api-shall-and-shall-nots
layout: project
status: active
year: 2025
role: Builder
summary: Field notes from production API work — idempotency, duplicate data, OAuth complexity hidden behind CLIs, and patterns that survive real traffic.
stack: [python, api, postgresql, oauth2, cli]
cover: /assets/img/projects/api.jpg
repo:
demo:
featured: false
category: Personal Projects
---

Working with APIs looks simple until production traffic, retries, and auth edge cases show up. This series captures the failures and the fixes.

## Themes

- Idempotent archiving and deduplication
- Database constraints as a safety net
- CLI tools that hide OAuth and enterprise API complexity
- Logging and monitoring that make the next incident shorter
