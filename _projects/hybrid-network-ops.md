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

A professional project: a multi-tenant B2B console for monitoring and operating hybrid networks. Resellers manage fleets of end-customer companies through platform, reseller, and company portals — with usage analytics, scheduled reports, alerts, support tickets, and an AI orchestration layer called **Vigil**.

<p class="project-shots-note">UI shots coming (scrubbed). Diagrams and decisions ship first.</p>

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

Vigil is the AI orchestration layer: an assistant service that calls platform APIs and tools under guardrails, rather than inventing fleet state. Details live in the [Vigil mini-series](/categories/ai/).

```mermaid
flowchart LR
  user[Operator] --> vigil[Vigil assistant]
  vigil --> tools[Tool / proposal layer]
  tools --> apis[Platform ticket and fleet APIs]
  apis --> db[(Ops data)]
```

## Stack

Python · Flask · Jinja · SQLAlchemy · PostgreSQL · Redis · Celery · Docker · Gunicorn · Starlink / Peplink / UniFi APIs

## Outcomes

- Three-tier SaaS portals with role-based access control  
- Starlink and Peplink sync for service lines, devices, and clients  
- Usage and reporting paths aimed at billing-cycle truth, not spreadsheet guesswork  
- Ticket threads with automation hooks for ops workflows  
- Vigil as a separate assistant surface over the same APIs  

## Hard decisions (short list)

1. **Tenancy by hostname** — keeps white-label routing explicit; custom domains need the same resolver.  
2. **Billing-cycle usage over naive date windows** — provider APIs punish wrong parameters with empty success responses.  
3. **Tickets as a first-class conversation** — customer-visible replies vs internal notes, with automation that must not leak.  
4. **Vigil as orchestration, not a second source of truth** — tools propose; platform APIs commit.

## How to read the series

Main arc (`series: hybrid-network-ops`, oldest → newest under Related posts):

1. [Why a professional ops console](/posts/hybrid-wan-ops-origin/)  
2. [Tenancy and portals](/posts/hybrid-wan-ops-tenancy/)  
3. [Starlink, Peplink, UniFi integrations](/posts/hybrid-wan-ops-integrations/)  
4. [Tickets and ops workflow](/posts/hybrid-wan-ops-tickets/)  
5. [Lessons from shipping under ops pressure](/posts/hybrid-wan-ops-lessons/)  

**Vigil mini-series** (under Current Career → AI):

1. [What Vigil is](/posts/vigil-what-it-is/)  
2. [Tools, guardrails, and chat surfaces](/posts/vigil-tools-and-guardrails/)  
3. [Assistant architecture](/posts/vigil-architecture/)  

## Related field notes

Hands-on networking posts (Peplink bonding, Starlink vs fibre, OpenWrt) stay under the [Networking Projects](/projects/networking-projects/) collection — complementary field notes, not this series.
