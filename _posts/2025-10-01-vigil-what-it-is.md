---
title: "What Vigil is: an AI assistant for network operations"
date: 2025-10-01 10:00:00 +0200
categories: [Current Career, AI]
tags: [ai, vigil, orchestration, networking, python]
project: hybrid-network-ops
series: vigil
mermaid: true
author: dadishimwe
permalink: /posts/vigil-what-it-is/
summary: >-
  Vigil is the AI orchestration layer on the hybrid WAN ops platform — assistants that call tools, not invent fleet state.
---

Vigil is not a second monitoring product. It is the **AI orchestration layer** that sits on top of the hybrid WAN ops platform: chat and Slack-facing surfaces that can inspect fleet context and propose ticket actions through the same APIs humans use.

## Why it exists

Operators already ask the same questions in chat:

- Which sites look unhealthy right now?  
- Open a ticket for this line with the right company context  
- Summarize what changed since yesterday  

Without orchestration, people paste screenshots into a general LLM and hope. With Vigil, the assistant is wired to **tools** that read tenancy-scoped data and draft actions the platform can validate.

```mermaid
flowchart LR
  ask[Operator question] --> vigil[Vigil]
  vigil --> decide[Plan / tool calls]
  decide --> read[Read fleet or ticket APIs]
  decide --> propose[Propose writes]
  propose --> guard[Guardrails]
  guard --> apis[Platform APIs commit]
```

## What Vigil is not

- Not a replacement for Starlink, Peplink, or UniFi provider portals  
- Not allowed to bypass tenancy or RBAC  
- Not the system of record — PostgreSQL and ticket rows remain authoritative  

## How this mini-series fits

The [main hybrid WAN ops series](/projects/hybrid-network-ops/) covers tenancy, integrations, tickets, and later production hardening (outbound mail, deep links, assignment). These three posts zoom into Vigil: tools and guardrails, then architecture. Vigil still commits through the same ticket APIs — it does not replace them.

---

**Next:** [Guardrails for an AI ops assistant: tools, proposals, and chat surfaces](/posts/vigil-tools-and-guardrails/)
