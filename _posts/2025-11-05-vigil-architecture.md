---
title: "Vigil architecture: an AI assistant beside the ops platform"
date: 2025-11-05 10:00:00 +0200
categories: [Current Career, AI]
tags: [ai, vigil, architecture, python, apis]
project: hybrid-network-ops
series: vigil
mermaid: true
author: dadishimwe
permalink: /posts/vigil-architecture/
summary: >-
  Assistant service beside the ops platform: APIs in, tools out, no second database of fleet truth.
---

Vigil’s architecture goal is dull on purpose: **one ops database, one ticket API, an assistant service that orchestrates.**

## Placement

```mermaid
flowchart TB
  subgraph clients [Clients]
    ui[Ops console UI]
    slack[Chat / Slack]
  end
  subgraph edge [Edge]
    web[Flask app]
    asst[Vigil assistant service]
  end
  subgraph data [Data plane]
    api[Ticket and fleet APIs]
    db[(PostgreSQL)]
    providers[Starlink / Peplink / UniFi sync]
  end
  ui --> web
  slack --> asst
  ui --> asst
  asst --> api
  web --> api
  api --> db
  providers --> db
```

The assistant service owns conversation state, model calls, and tool routing. It does not own a parallel copy of usage tables. When sync is wrong, Vigil should surface uncertainty — not invent compensating fiction.

## Implementation sketch

| Piece | Role |
|-------|------|
| Assistant service | Sessions, model I/O, tool dispatch |
| Platform APIs | Authoritative reads/writes with tenancy + RBAC |
| Proposal guard | Blocks unsafe ticket mutations |
| Console / Slack adapters | Auth and UX only |

Python on both sides keeps types and auth headers consistent. Docker Compose ships the assistant beside web and workers when enabled; local dev can omit it.

## Why not embed the model in Flask request workers

- Timeouts and streaming do not match typical request/response page loads  
- Independent scale and failure domains  
- Clearer security review boundary for keys and tool allowlists  

## Closing the loop

Vigil only pays off if the [hybrid WAN ops platform](/projects/hybrid-network-ops/) underneath is honest: tenancy, sync, and tickets. The main series and this mini-series are meant to be read together — ops foundation first, orchestration second.

---

**Previous:** [Guardrails for an AI ops assistant: tools, proposals, and chat surfaces](/posts/vigil-tools-and-guardrails/)
