---
title: Hybrid WAN ops platform
slug: hybrid-network-ops
layout: project
status: active
year: 2025
role: Designer & builder (professional)
summary: Multi-tenant ops console for hybrid WANs — Starlink, Peplink, and UniFi telemetry, usage reporting, tickets, and Vigil AI orchestration.
stack: [python, flask, postgresql, redis, celery, docker, starlink, peplink, unifi, javascript]
repo:
demo:
featured: true
hide_cover: true
mermaid: true
category: Current Career
---

A professional project: a multi-tenant B2B console for monitoring and operating hybrid networks. Resellers (MSPs) manage fleets of end-customer companies through platform, reseller, and company portals — with usage analytics, scheduled reports, alerts, support tickets, and an AI orchestration layer called **Vigil**.

## The problem

Hybrid WAN fleets do not fail in one dashboard. Usage lives in a provider portal, devices in another, campus Wi‑Fi in a third, and “what the customer was told” lives in email threads. At small scale, spreadsheets and tab-hopping work. At dozens of companies and hundreds of lines, humans become a lossy cache: wrong billing windows, missed failovers, and tickets that never attach to the device that actually hurt. This console exists so **fleet truth, support conversation, and later AI assistance** share one tenancy model and one database.

<p class="project-shots-note">UI shots coming (scrubbed). Diagrams and decisions ship first.</p>

## System context

```mermaid
flowchart TB
  subgraph portals [Portals]
    plat[Platform]
    res[Reseller]
    co[Company]
  end
  subgraph edge [Edge]
    host[Hostname resolver]
  end
  subgraph core [Ops core]
    web[Flask app]
    db[(PostgreSQL)]
    redis[(Redis)]
    workers[Celery workers]
  end
  subgraph providers [Providers]
    sl[Starlink]
    pp[Peplink]
    uf[UniFi]
  end
  subgraph assist [Assist]
    vigil[Vigil]
  end
  plat --> host
  res --> host
  co --> host
  host --> web
  web --> db
  web --> redis
  workers --> redis
  workers --> db
  workers --> sl
  workers --> pp
  workers --> uf
  vigil --> web
```

## Progress timeline

Narrative phases (not a public changelog):

| Phase | Focus | What “done” looked like |
|-------|--------|-------------------------|
| Foundations | Tenancy + portals | Hostname → portal type → RBAC; company users cannot wander |
| Fleet truth | Starlink / Peplink / UniFi sync | Workers own provider I/O; UI reads PostgreSQL |
| Ops conversation | Tickets | Public vs internal comments; device-linked threads |
| Orchestration | Vigil | Tools + proposals over the same APIs |
| Hardening | Email, links, assignment | Ops inbox notify, tenant deep links, routing/queue UX |

## Integrations

<ul class="integration-logos">
  <li>
    <img src="{{ '/assets/img/logos/starlink.svg' | relative_url }}" alt="" width="24" height="24">
    Starlink
  </li>
  <li>
    <img src="{{ '/assets/img/logos/peplink.svg' | relative_url }}" alt="" width="24" height="24">
    Peplink
  </li>
  <li>
    <img src="{{ '/assets/img/logos/unifi.svg' | relative_url }}" alt="" width="24" height="24">
    UniFi
  </li>
</ul>

Live diagnostics and billing-cycle usage from Starlink service lines and Peplink devices (DPI / clients where available), plus UniFi site context for campus-side visibility.

## Tenancy model

Hostname resolution maps each request to a portal and tenant context. One helper decides platform vs reseller vs company — no hard-coded production hostnames in application logic.

```mermaid
flowchart LR
  req[Incoming request] --> host[Hostname resolver]
  host -->|platform| plat[Platform portal]
  host -->|reseller subdomain| res[Reseller portal]
  host -->|company under reseller| co[Company portal]
  host -->|unknown| unk[Unknown / reject]
  res --> fleet[Fleet devices and usage]
  co --> self[Own lines and tickets]
```

## Sync and workers

Background jobs keep provider data fresh without blocking the request path: Celery workers for Starlink / Peplink sync, scheduled reports, and alert evaluation; Redis as the broker; PostgreSQL as the system of record.

```mermaid
flowchart TB
  api[Provider APIs] --> workers[Celery workers]
  workers --> db[(PostgreSQL)]
  beat[Celery beat] --> workers
  web[Flask / Gunicorn] --> db
  web --> redis[(Redis)]
  workers --> redis
```

## Where Vigil sits

Vigil is the AI orchestration layer: an assistant service that calls platform APIs and tools under guardrails, rather than inventing fleet state. Details live in the [Vigil mini-series](/posts/vigil-what-it-is/).

```mermaid
flowchart LR
  user[Operator] --> vigil[Vigil assistant]
  vigil --> tools[Tool / proposal layer]
  tools --> apis[Platform ticket and fleet APIs]
  apis --> db[(Ops data)]
```

## Challenge index

Problems that taught more than green paths:

- [Empty authenticated usage responses](/posts/hybrid-wan-ops-integrations/) — “success” with zero rows  
- [Custom domains and wrong deep links](/posts/hybrid-wan-ops-tenant-links/) — email “Open ticket” on the wrong host  
- [Celery + Flask templates without a login](/posts/hybrid-wan-ops-outbound-email/) — branded mail became plain fallback  
- [Ticket notify blast vs ops inbox](/posts/hybrid-wan-ops-outbound-email/) — who should get “new ticket” mail  
- [Assignment and keyword routing](/posts/hybrid-wan-ops-assignment-routing/) — department on create, assignee usually later  

## Stack

Python · Flask · Jinja · SQLAlchemy · PostgreSQL · Redis · Celery · Docker · Gunicorn · Starlink / Peplink / UniFi APIs

## Outcomes

- Three-tier SaaS portals with role-based access control  
- Starlink and Peplink sync for service lines, devices, and clients  
- Usage and reporting paths aimed at billing-cycle truth, not spreadsheet guesswork  
- Ticket threads with automation hooks for ops workflows  
- Vigil as a separate assistant surface over the same APIs  
- Outbound ticket mail and deep links that respect tenant branding and hosts  

## Hard decisions (short list)

1. **Tenancy by hostname** — keeps white-label routing explicit; custom domains need the same resolver.  
2. **Billing-cycle usage over naive date windows** — provider APIs punish wrong parameters with empty success responses.  
3. **Tickets as a first-class conversation** — customer-visible replies vs internal notes, with automation that must not leak.  
4. **Vigil as orchestration, not a second source of truth** — tools propose; platform APIs commit.  
5. **Background jobs render without request session** — email HTML must not depend on Flask-Login context processors.

## How to read the series

**Foundation arc** (`series: hybrid-network-ops`):

1. [Why a professional ops console](/posts/hybrid-wan-ops-origin/)  
2. [Tenancy and portals](/posts/hybrid-wan-ops-tenancy/)  
3. [Starlink, Peplink, UniFi integrations](/posts/hybrid-wan-ops-integrations/)  
4. [Tickets and ops workflow](/posts/hybrid-wan-ops-tickets/)  
5. [Lessons from shipping under ops pressure](/posts/hybrid-wan-ops-lessons/)  

**Production hardening arc** (same series, after the foundation pause):

6. [Outbound email in workers](/posts/hybrid-wan-ops-outbound-email/)  
7. [Tenant deep links](/posts/hybrid-wan-ops-tenant-links/)  
8. [Assignment and routing](/posts/hybrid-wan-ops-assignment-routing/)  

**Vigil mini-series** (`series: vigil`, under Current Career → AI):

1. [What Vigil is](/posts/vigil-what-it-is/)  
2. [Tools, guardrails, and chat surfaces](/posts/vigil-tools-and-guardrails/)  
3. [Assistant architecture](/posts/vigil-architecture/)  

## Related field notes

Hands-on networking posts (Peplink bonding, Starlink vs fibre, OpenWrt) stay under the [Networking Projects](/projects/networking-projects/) collection — complementary field notes, not this series.
