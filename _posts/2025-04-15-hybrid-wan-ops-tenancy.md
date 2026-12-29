---
title: "Designing multi-tenant access for a Starlink and Peplink console"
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

**One resolver everywhere.** Templates, APIs, and background job enqueue paths must agree on the same host-info idea: type, reseller identity, optional company identity. Duplicating hostname parsing in a route “just this once” is how you get privilege bugs.

**Config-driven domains, not hard-coded production names.** Primary domain and platform host come from environment. That keeps white-label and staging from forking the codepath.

**RBAC on top of tenancy, not instead of it.** Permissions (`tickets.manage`, report schedules, device views) assume the tenant boundary already held. A permission bit never expands which tenant you are in.

**Company portal is not a thin skin over reseller.** Company users get a deliberate subset — their lines, their tickets — so a shared browser history cannot wander into sibling companies.

## Tenancy vs permissions (the trap)

People conflate “can manage tickets” with “can see every company.” In this model they are orthogonal:

| Layer | Question it answers |
|-------|---------------------|
| Tenancy | Which reseller / company is this request *in*? |
| RBAC | Inside that boundary, what may this user *do*? |

If you only check RBAC, a stolen session on the wrong host is still catastrophic. If you only check tenancy, every company user becomes an admin of their own slice.

## What broke

Subdomain edge cases all wanted special cases: `www`, legacy hosts, and especially **custom domains** that look nothing like `reseller.example`. The first custom-domain cut still fell back to a global “primary” host for some outbound links — fine for login branding, wrong for “open this ticket” URLs. That story continues in [Tenant deep links](/posts/hybrid-wan-ops-tenant-links/).

## How we fixed the thinking

Special cases still return the **same structured result** from one helper; they do not invent a second tenancy story in the view layer. Pseudocode shape:

```text
info = host_routing.resolve(Host, config)
# info.portal_type in {platform, reseller, company, unknown}
# info.tenant_id, info.company_id (optional)
assert business_logic(info)  # never re-parse Host ad hoc
```

Tests that only cover the happy subdomain miss the hosts customers actually type.

## What hurt in practice

- Staging and production must exercise the same resolver with different config, not different code.  
- Background jobs have no `Host` header — anything they emit (email links, Slack buttons) needs an explicit tenant base URL strategy.  
- “Just this once” hostname checks in a template are privilege bugs waiting for a merge.

Next up: how Starlink, Peplink, and UniFi data actually lands in PostgreSQL without blocking the UI.

---

**Previous:** [Why I built an ops console for Starlink and Peplink fleets](/posts/hybrid-wan-ops-origin/)

**Next:** [Syncing Starlink, Peplink, and UniFi APIs with Celery](/posts/hybrid-wan-ops-integrations/)
