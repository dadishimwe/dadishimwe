---
title: "Tenancy and portals"
date: 2025-04-15 10:00:00 +0200
categories: [Current Career, Hybrid Network Ops]
tags: [networking, multi-tenant, flask, python, saas]
project: hybrid-network-ops
series: hybrid-network-ops
mermaid: true
author: dadishimwe
permalink: /posts/hybrid-wan-ops-tenancy/
summary: >-
  Hostname → portal type → tenant context: the design that keeps platform, reseller, and company views honest.
---

Multi-tenant networking software fails in boring ways: the wrong company sees the wrong service line, or a reseller admin inherits platform powers by accident. The hard requirement for this ops console was simple to say and annoying to implement: **every request must resolve to exactly one portal context before business logic runs.**

## Portal types

| Portal | Who | Sees |
|--------|-----|------|
| Platform | Internal operators | Cross-tenant administration |
| Reseller | Partner / MSP staff | Their companies, fleet, tickets |
| Company | End-customer users | Their own lines, devices, tickets |

Unknown hostnames do not get a soft landing into “maybe reseller.” They stop at the edge.

```mermaid
flowchart TB
  http[HTTP request] --> resolve[Canonical hostname helper]
  resolve --> t{Portal type?}
  t -->|platform| P[Platform context]
  t -->|reseller| R[Tenant = reseller]
  t -->|company| C[Tenant + company]
  t -->|unknown| X[Reject / unknown]
  R --> rbac[RBAC checks]
  C --> rbac
  P --> rbac
  rbac --> view[Authorized view and APIs]
```

## Design decisions

**One resolver everywhere.** Templates, APIs, and background job enqueue paths must agree on the same `HostInfo` idea: type, reseller identity, optional company identity. Duplicating hostname parsing in a route “just this once” is how you get privilege bugs.

**Config-driven domains, not hard-coded production names.** Primary domain and platform host come from environment. That keeps white-label and staging from forking the codepath.

**RBAC on top of tenancy, not instead of it.** Permissions (`tickets.manage`, report schedules, device views) assume the tenant boundary already held. A permission bit never expands which tenant you are in.

**Company portal is not a thin skin over reseller.** Company users get a deliberate subset — their lines, their tickets — so a shared browser history cannot wander into sibling companies.

## What hurt

Subdomain edge cases (www, legacy hosts, custom domains) all want special cases. The rule that kept us honest: special cases still return the same structured result from the helper; they do not invent a second tenancy story in the view layer.

Next up: how Starlink, Peplink, and UniFi data actually lands in PostgreSQL without blocking the UI.

---

**Previous:** [Why a professional ops console](/posts/hybrid-wan-ops-origin/)

**Next:** [Starlink, Peplink, UniFi integrations](/posts/hybrid-wan-ops-integrations/)
