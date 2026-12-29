---
title: "Fixing email deep links in a multi-tenant app with custom domains"
date: 2025-11-25 10:00:00 +0200
categories: [Current Career, Hybrid Network Ops]
tags: [networking, multi-tenant, flask, python, saas]
project: hybrid-network-ops
series: hybrid-network-ops
mermaid: true
author: dadishimwe
permalink: /posts/hybrid-wan-ops-tenant-links/
summary: >-
  Why “Open ticket” in email must resolve verified custom domain → tenant domain → platform fallback — never a global primary host alone.
---

Outbound ticket mail is useless if the button opens the **wrong host**. Operators land on a platform marketing domain, lose reseller branding, or hit a login cookie that belongs to another portal. The bug is rarely “bad HTML.” It is **which base URL the worker chose** when there was no `Host` header.

## Resolution order

Background jobs cannot call `request.host`. They need an explicit tenant public origin:

```mermaid
flowchart TB
  start[Need ticket URL] --> v{Verified active custom domain?}
  v -->|yes| a[https://custom.example]
  v -->|no| t{Tenant custom_domain set?}
  t -->|yes| b[https://tenant.example]
  t -->|no| p[Platform public base + optional subdomain]
  a --> path[/reseller/tickets/id]
  b --> path
  p --> path
```

Same helper should feed Slack buttons and any other deep link a worker emits.

## What broke

Email used a global `PRIMARY_DOMAIN` / env custom domain path that ignored the reseller’s verified host. Graph delivered fine. The link looked professional and pointed at the wrong place. Support screen-shares started with “why am I on this domain?”

This is the twin of the [tenancy](/posts/hybrid-wan-ops-tenancy/) lesson: special hosts must still return one structured answer — including when the “request” is a Celery task.

## How we fixed the thinking

```text
base = tenant_public_base(tenant)
# 1) CustomDomain row: active + verified
# 2) else tenant.custom_domain (normalize strip scheme)
# 3) else resolve_public_app_base_url(config, tenant_subdomain)
url = f"{base}/reseller/tickets/{ticket_id}"
```

- Prefer **https** always for mailed links.  
- Strip accidental `http://` stored in tenant fields.  
- Do not hard-code production hostnames in application code — config + tenant rows only.  
- Test with a fixture tenant whose custom domain differs from `PRIMARY_DOMAIN`.

## Why Slack and email share the helper

Duplicating “build ticket URL” in two notify modules guarantees drift. One function, two callers. When custom domains change, both channels stay honest.

## Habits

- Treat deep-link base URL as part of tenancy, not as email chrome.  
- When debugging “wrong site,” check the **outbound log’s HTML** for the href host before blaming DNS.  
- Company portal links (if you mail clients later) need the company host story — do not reuse reseller paths blindly.

---

**Previous:** [Sending ticket emails from Celery workers without a Flask login session](/posts/hybrid-wan-ops-outbound-email/)

**Next:** [Ticket assignment and keyword routing for a network support team](/posts/hybrid-wan-ops-assignment-routing/)
