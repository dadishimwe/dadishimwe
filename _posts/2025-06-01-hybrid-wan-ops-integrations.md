---
title: "Syncing Starlink, Peplink, and UniFi APIs with Celery"
date: 2025-06-01 10:00:00 +0200
categories: [Current Career, Hybrid Network Ops]
tags: [starlink, peplink, unifi, celery, postgresql, networking, apis]
project: hybrid-network-ops
series: hybrid-network-ops
mermaid: true
author: dadishimwe
permalink: /posts/hybrid-wan-ops-integrations/
summary: >-
  Celery sync, billing-cycle usage, and the empty-success traps in provider APIs — how fleet data enters the ops console.
---

<ul class="integration-logos">
  <li>
    <img src="/assets/img/logos/starlink.svg" alt="" width="24" height="24">
    Starlink
  </li>
  <li>
    <img src="/assets/img/logos/peplink.svg" alt="" width="24" height="24">
    Peplink
  </li>
  <li>
    <img src="/assets/img/logos/unifi.svg" alt="" width="24" height="24">
    UniFi
  </li>
</ul>

The console is only as trustworthy as its sync. Starlink service lines, Peplink devices and clients, and UniFi site context each have different API shapes — and different ways to return “success” with no data when you ask the wrong question.

## Sync shape

Request handlers read from PostgreSQL. Celery workers talk to providers. Beat schedules keep the fleet warm. Redis is the broker, not the system of record.

```mermaid
flowchart LR
  beat[Celery beat] --> q[Redis queue]
  q --> w[Workers]
  w --> sl[Starlink API]
  w --> pp[Peplink InControl]
  w --> uf[UniFi / site APIs]
  w --> db[(PostgreSQL)]
  web[Flask app] --> db
```

## Starlink

Service-line metadata sync was the easy win. **Usage** was not. Provider usage endpoints are sensitive to billing-cycle parameters: ask for the wrong window and you can get an authenticated, empty payload that looks like “everyone used zero.”

```mermaid
flowchart TB
  ask[Ask usage API] --> ok{HTTP 200?}
  ok -->|no| fail[Hard failure / retry]
  ok -->|yes| rows{Rows present?}
  rows -->|no| suspect[Suspicious empty success]
  rows -->|yes| store[Upsert usage facts]
  suspect --> log[Log and alert]
  suspect --> ui[UI shows unsynced not zero]
```

The lasting lesson: treat usage sync as a **contract against billing cycles**, log empty successes as suspicious, and compare parsing against known-good fixtures before blaming the database.

## Peplink

Device inventory and client discovery can succeed while per-device bandwidth returns “no usage records” for an entire fleet. Iteration is often per device (org → group → device), not one bulk call.

| Path | Typical shape | Failure mode |
|------|---------------|--------------|
| Inventory | Org / group / device walk | Partial fleet if one group 404s |
| Clients / DPI | Per device | Blank ≠ healthy |
| Usage | Per device, time window | Empty success if window wrong |

DPI and client counts are useful for ops narratives; they still need clear **“unsynced vs measured zero”** semantics in the UI so operators do not trust a blank as a clean bill of health.

## UniFi

UniFi fills the campus-side story — sites and controllers that sit behind the WAN edge. The integration priority was **context next to WAN telemetry**, not replacing UniFi’s own management plane. Same tenancy rules: a company portal only sees its sites.

## What broke

A “green” sync job wrote zeros (or nothing) for a whole reseller fleet after a cycle-boundary change. The UI looked calm. Customers were not. The bug was not PostgreSQL — it was trusting HTTP 200 without treating emptiness as a first-class signal.

## How we fixed the thinking

- Encrypt provider credentials at rest; never log tokens.  
- Idempotent upserts on provider IDs so retries do not duplicate fleet rows.  
- Prefer reading stored snapshots in the UI; live fetches stay opt-in where latency or rate limits hurt.  
- Alert and report jobs consume the **same tables** the console shows — one truth.  
- Golden fixtures for usage payloads before inventing more schema.

When the fleet view is honest, the next pressure is human: tickets when something is wrong.

---

**Previous:** [Designing multi-tenant access for a Starlink and Peplink console](/posts/hybrid-wan-ops-tenancy/)

**Next:** [Building tenant-safe support tickets into a network ops console](/posts/hybrid-wan-ops-tickets/)
