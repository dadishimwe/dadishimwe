---
title: "Building tenant-safe support tickets into a network ops console"
date: 2025-08-01 10:00:00 +0200
categories: [Current Career, Hybrid Network Ops]
tags: [networking, python, flask, automation, support]
project: hybrid-network-ops
series: hybrid-network-ops
mermaid: true
author: dadishimwe
permalink: /posts/hybrid-wan-ops-tickets/
summary: >-
  Support threads as a product surface: public replies, internal notes, automation, and tenancy-safe ticket APIs.
---

Telemetry tells you a line is unhappy. Tickets are how humans agree on what to do next. In this ops console, tickets are not a bolt-on helpdesk clone — they are a tenancy-aware conversation attached to the same companies and devices the fleet view already knows.

## Thread model

A ticket carries subject, status, priority, optional device or service-line links, and a comment stream. Comments are either:

- **Customer-visible** — what the company portal can read and reply to  
- **Internal notes** — reseller/platform only  

That split is enforced in APIs and templates, not by hoping agents remember which box they checked.

```mermaid
flowchart TB
  open[Ticket opened] --> thread[Comment thread]
  thread --> pub[Public / customer reply]
  thread --> note[Internal note]
  pub --> company[Visible on company portal]
  note --> staff[Reseller / platform only]
  auto[Automation events] --> thread
```

## Departments and routing (preview)

Tickets can attach to a **department** (finance, tech support, …) via keyword routing when a client opens a case. An **assignee** usually appears later, when a human takes the work. Client create almost never picks a person — the ticket did not exist yet. Full story: [Assignment and routing](/posts/hybrid-wan-ops-assignment-routing/).

## Automation without leaking

Automation can acknowledge openings, nudge stale tickets, or post system events into the thread. Rules of thumb that stuck:

1. Automation authors are labeled clearly (not impersonating a human).  
2. Default to **internal** when the source is alert- or assistant-driven until promotion is explicit.  
3. Idempotent “we already said this” checks beat duplicate welcome spam.  
4. Soft-delete and audit trails matter more once legal and customer trust enter the chat.

## Who gets “new ticket” email?

The first notify design fell back to “every staff user who can view tickets.” That feels helpful until a shared mailbox and twenty agents all get the same blast. The better rule: **ops inbox** (Graph/SMTP from-address or an explicit notify list), plus department/assignee when present — never invent a staff directory. Deep dive: [Outbound email in workers](/posts/hybrid-wan-ops-outbound-email/).

## UX that ops will actually use

Reseller side: full thread, sidebar metadata, assignees, status/priority controls. Company side: a calmer conversation view — subject, status, replies — with ticket info available without dumping internal fields. Breadcrumbs that show the ticket number (`Tickets / T-…`) sound cosmetic; they cut “which ticket is this?” noise in screen shares.

## APIs

Ticket list/detail/comment endpoints sit behind the same hostname tenancy helper as the rest of the app. Company-scoped routes never accept a raw ticket ID from another tenant and “fix” later. RBAC (`tickets.manage` and friends) gates write paths after the tenant boundary holds.

Conceptual shape (not a real module path):

```text
create_ticket(tenant, company, subject, body, author_company_user?)
  → apply_routing(subject, body)   # may set department
  → persist + optional public seed comment
  → if author_company_user: enqueue ticket_created_email
```

Vigil can propose ticket actions later — but proposals still commit through these APIs. That boundary is the whole point of the [Vigil series](/posts/vigil-what-it-is/).

---

**Previous:** [Syncing Starlink, Peplink, and UniFi APIs with Celery](/posts/hybrid-wan-ops-integrations/)

**Next:** [Lessons from shipping a network ops platform under pressure](/posts/hybrid-wan-ops-lessons/)
