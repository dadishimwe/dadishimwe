---
title: "Tickets and ops workflow"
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

## Automation without leaking

Automation can acknowledge openings, nudge stale tickets, or post system events into the thread. Rules of thumb that stuck:

1. Automation authors are labeled clearly (not impersonating a human).  
2. Default to **internal** when the source is alert- or assistant-driven until promotion is explicit.  
3. Idempotent “we already said this” checks beat duplicate welcome spam.  
4. Soft-delete and audit trails matter more once legal and customer trust enter the chat.

## UX that ops will actually use

Reseller side: full thread, sidebar metadata, assignees, status/priority controls. Company side: a calmer conversation view — subject, status, replies — with ticket info available without dumping internal fields. Breadcrumbs that show the ticket number (`Tickets / T-…`) sound cosmetic; they cut “which ticket is this?” noise in screen shares.

## APIs

Ticket list/detail/comment endpoints sit behind the same hostname tenancy helper as the rest of the app. Company-scoped routes never accept a raw ticket ID from another tenant and “fix” later. RBAC (`tickets.manage` and friends) gates write paths after the tenant boundary holds.

Vigil can propose ticket actions later — but proposals still commit through these APIs. That boundary is the whole point of the [Vigil series](/posts/vigil-what-it-is/).

---

**Previous:** [Starlink, Peplink, UniFi integrations](/posts/hybrid-wan-ops-integrations/)

**Next:** [Lessons from shipping under ops pressure](/posts/hybrid-wan-ops-lessons/)
