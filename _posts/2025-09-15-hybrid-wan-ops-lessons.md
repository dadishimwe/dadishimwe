---
title: "Lessons from shipping a network ops platform under pressure"
date: 2025-09-15 10:00:00 +0200
categories: [Current Career, Hybrid Network Ops]
tags: [networking, python, celery, multi-tenant, lessons]
project: hybrid-network-ops
series: hybrid-network-ops
mermaid: true
author: dadishimwe
permalink: /posts/hybrid-wan-ops-lessons/
summary: >-
  What held up, what I would redo, and the habits that keep a hybrid WAN ops platform honest in production.
---

Closing the **foundation arc**: not a changelog dump — the lessons that change how I would start the next platform. Production kept teaching after this post; those stories live in the hardening arc that follows.

## What worked

- **Hostname tenancy as a single helper** — boring, testable, hard to bypass once it is cultural.  
- **Workers own provider I/O** — the web process stays snappy; sync failures show up as job metrics, not hung page loads.  
- **Tickets as conversations with visibility rules** — matches how support actually talks.  
- **Documenting decisions while shipping** — handoff notes and architecture pages saved weeks when usage sync looked “fine” and was empty.

## What I would redo

1. **Usage contracts first.** Build a tiny golden-fixture harness against Starlink and Peplink usage payloads before inventing tables. Empty authenticated responses wasted more calendar than schema debates.  
2. **Stricter “unsynced vs zero” UI from day one.** Operators will trust a blank chart if you let them.  
3. **Custom domains earlier in the resolver tests.** They always arrive “next sprint.”  
4. **Assistant boundaries before chat UI polish.** Vigil belongs behind tools and proposals; chat chrome is the easy part.  
5. **Email and deep links as first-class worker outputs.** Anything a job sends must not assume a logged-in request.

```mermaid
flowchart LR
  pressure[Ops pressure] --> ship[Ship thin vertical slices]
  ship --> measure[Measure empty syncs and RBAC misses]
  measure --> harden[Harden contracts and tenancy]
  harden --> assist[Add Vigil on top of APIs]
  assist --> mail[Harden outbound mail and links]
```

## Habits worth keeping

- Prefer one source of truth for fleet and tickets.  
- Log suspicious empty successes.  
- Never let a permission bit widen a tenant boundary.  
- Write the public story without customer names, product codenames you cannot share, or live hostnames — the architecture still teaches.  
- When Graph says “sent,” still check whether humans got the **branded** body or a fallback.

## Where to go next

Foundation pause ends here. The **production hardening** posts dig into failures that only showed up after real customers opened tickets:

1. [Sending ticket emails from Celery workers without a Flask login session](/posts/hybrid-wan-ops-outbound-email/) — Celery, Graph, and branded HTML  
2. [Fixing email deep links in a multi-tenant app with custom domains](/posts/hybrid-wan-ops-tenant-links/) — custom domain vs platform primary host  
3. [Ticket assignment and keyword routing for a network support team](/posts/hybrid-wan-ops-assignment-routing/) — departments, keywords, unassigned queue  

Also:

- Project hub: [Hybrid WAN ops platform](/projects/hybrid-network-ops/)  
- Vigil mini-series: [What Vigil is](/posts/vigil-what-it-is/)  
- Field notes: [Networking Projects](/projects/networking-projects/)  

UI screenshots will land on the hub once they are scrubbed. Until then, the diagrams and decision arcs are the durable artifact.

---

**Previous:** [Building tenant-safe support tickets into a network ops console](/posts/hybrid-wan-ops-tickets/)

**Next:** [Sending ticket emails from Celery workers without a Flask login session](/posts/hybrid-wan-ops-outbound-email/)
