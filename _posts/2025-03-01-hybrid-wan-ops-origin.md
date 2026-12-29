---
title: "Why I built an ops console for Starlink and Peplink fleets"
date: 2025-03-01 10:00:00 +0200
categories: [Current Career, Hybrid Network Ops]
tags: [networking, starlink, peplink, python, flask, multi-tenant]
project: hybrid-network-ops
series: hybrid-network-ops
mermaid: true
author: dadishimwe
permalink: /posts/hybrid-wan-ops-origin/
summary: >-
  From spreadsheet usage tallies to a multi-tenant hybrid WAN ops platform — the problem that forced an actual product.
---

Enterprise hybrid WANs do not fail loudly in one place. A Starlink line burns through a billing cycle, a Peplink Balance fails over without anyone noticing until a ticket arrives, and someone still has a spreadsheet open that claims to be the source of truth. That friction is why this professional project started — not as a demo dashboard, but as an ops console teams could live in.

## The pain

Early workflows looked familiar to anyone who has run multi-site connectivity:

- Export usage from provider portals  
- Paste into sheets for “who is over plan”  
- Chase devices in a second UI when a site goes yellow  
- Reconstruct history when a customer asks what happened last Thursday  

That works for five sites. It lies at fifty. Provider APIs already know the answers; humans were the slow, lossy cache.

The cost was not only time. It was **trust**: a customer hears “you are under plan” from a sheet that used the wrong cycle window, while the provider portal quietly disagrees. Ops people stop believing their own tools.

## What “success” meant

Before the first multi-tenant cut, success was concrete:

1. One place to see Starlink service lines and Peplink devices for a reseller’s fleet  
2. Usage that respected **billing cycles**, not arbitrary calendar guesses  
3. Portals that matched who was asking (platform, reseller, company)  
4. A path to tickets and later AI assistance without forking the data model  

```mermaid
flowchart LR
  sheets[Spreadsheets and portal hopping] --> apis[Provider APIs]
  apis --> console[Ops console]
  console --> portals[Platform / reseller / company]
  console --> jobs[Background sync and reports]
```

## Why Flask + Jinja first (not a SPA)

The first customers of this console were operators under pressure, not product designers. A server-rendered console meant:

- One deploy shape (Docker + Gunicorn) without a separate frontend release train  
- Templates that could share tenancy helpers with APIs  
- Fast iteration on tables, filters, and ticket threads  

A polished SPA can come later. **Wrong usage numbers with a beautiful chart** still fail the job. PostgreSQL as system of record, Redis + Celery for sync and scheduled work, Docker for the same shape in staging and production — that was enough scaffolding to ship vertical slices.

## What broke early

The first “it works on my laptop” demos collapsed under three boring realities:

1. **Provider APIs are not spreadsheets.** Authenticated empty payloads look like success.  
2. **Who is asking matters more than which widget you render.** A company user must never see a sibling company’s line.  
3. **Sync cannot sit in the request path.** A Peplink org walk can take minutes; the page must not.

Those three failures became the first three design pillars: billing-cycle contracts, hostname tenancy, and workers that own provider I/O.

## How we fixed the thinking

Stop asking “can we show a dashboard?” Start asking “what is the single source of truth after refresh, and who is allowed to see it?” Everything else — tickets, Vigil, branded email — hangs off that answer.

## What this series is

**Foundation arc:** tenancy, integrations, tickets, and lessons.  
**Hardening arc:** outbound email in workers, tenant deep links, assignment/routing.  
**Vigil** has its [own mini-series](/posts/vigil-what-it-is/). Field notes on Peplink bonding and Starlink vs fibre stay in [Networking Projects](/projects/networking-projects/).

Project hub: [Hybrid WAN ops platform](/projects/hybrid-network-ops/).

---

**Next:** [Designing multi-tenant access for a Starlink and Peplink console](/posts/hybrid-wan-ops-tenancy/)
