---
title: "Why a professional ops console"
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

## What “success” meant

Before the first multi-tenant cut, success was concrete:

1. One place to see Starlink service lines and Peplink devices for a reseller’s fleet  
2. Usage that respected **billing cycles**, not arbitrary calendar guesses  
3. Portals that matched who was asking (platform, reseller, company)  
4. A path to tickets and later AI assistance without forking the data model  

The stack settled on Flask + Jinja for the console, PostgreSQL for durable state, Redis + Celery for sync and scheduled work, Docker for deploy shape. Fancy SPA chrome could wait; correctness under ops pressure could not.

```mermaid
flowchart LR
  sheets[Spreadsheets and portal hopping] --> apis[Provider APIs]
  apis --> console[Ops console]
  console --> portals[Platform / reseller / company]
  console --> jobs[Background sync and reports]
```

## What this series is

This arc is the build narrative: tenancy, integrations, tickets, and lessons. Vigil — the AI orchestration layer — has its [own mini-series](/posts/vigil-what-it-is/) under AI. Field notes on Peplink bonding and Starlink vs fibre stay in [Networking Projects](/projects/networking-projects/).

Project hub: [Hybrid WAN ops platform](/projects/hybrid-network-ops/).

---

**Next:** [Tenancy and portals](/posts/hybrid-wan-ops-tenancy/)
