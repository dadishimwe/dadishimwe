---
title: "Ticket assignment and keyword routing for a network support team"
date: 2025-12-05 10:00:00 +0200
categories: [Current Career, Hybrid Network Ops]
tags: [networking, python, flask, automation, ux]
project: hybrid-network-ops
series: hybrid-network-ops
mermaid: true
author: dadishimwe
permalink: /posts/hybrid-wan-ops-assignment-routing/
summary: >-
  Departments, keyword routing on create, and an unassigned queue that ops can scan — without pretending clients pick an assignee.
---

Fleet alerts create urgency. Tickets create ownership. Between “something is wrong” and “this human owns it” sits **routing**: departments, keyword rules, and a queue of work that still has no name on it.

## Mental model

| Concept | Set when? | Typical owner |
|---------|-----------|---------------|
| Department | Often at create (rules or manual) | Team / queue |
| Assignee | Usually after a human takes it | Person |
| Unassigned open/pending | Until assignee set | Ops inbox + queue UI |

A **company portal user** opening a ticket does not assign a reseller agent. The ticket never existed before submit. Follow-ups on the same thread are not a new “created” event — they are conversation.

```mermaid
flowchart TB
  create[Client creates ticket] --> route{Keyword rule match?}
  route -->|yes| dept[Set department]
  route -->|no| bare[No department]
  dept --> mail[Notify ops inbox + dept members]
  bare --> mail2[Notify ops inbox only]
  mail --> queue[Unassigned queue]
  mail2 --> queue
  queue --> take[Staff assigns self or peer]
```

## Keyword routing

Rules are boring on purpose: name, keywords, target department, priority order, active flag. Lower priority number runs first. A test box on the Assignment page (“subject line to test”) beats guessing in production.

Rules of thumb:

- Prefer a few sharp keywords over a novel of soft matches.  
- Inactive rules stay in the table for history; they do not fire.  
- Routing sets **department**, not a person — people still claim work.

## Assignment UI that does not fight the eye

An early “Unassigned queue” card stuffed a full tickets table into a narrow panel: headers, wrapping subjects, empty state fighting the table. Ops ignored it.

A better shape for that card:

- Count chip when the queue is non-empty  
- Compact rows: ticket number · company · subject clamp  
- Status + priority badges  
- Equal-height panel beside staff workload  
- Empty state that hides the list, not headers over a void  

Workload and queue are **scan surfaces**, not the full ticket list (that stays on All tickets with filters).

## What broke

Two confusions showed up in real ops chat:

1. “Why did department members get mail if nobody was assigned?” — because routing matched.  
2. “Why only the shared inbox?” — because nothing matched and no assignee existed yet. Both are correct under the [notify rules](/posts/hybrid-wan-ops-outbound-email/).

## How we fixed the thinking

Document the create path in human language next to the UI:

```text
create → optional apply_routing(subject, body)
      → persist
      → if company author: enqueue created email
      → humans assign later from queue or detail
```

Do not teach operators that “client create implies assignee.” Teach them that **routing is optional automation**; ownership is still a human click.

## Habits

- Keep department membership small enough that notify stays useful.  
- Unassigned queue is a attention tool — link out to the full filtered list.  
- When debugging “wrong team got the ticket,” test the subject against rules before blaming the client portal.

---

**Previous:** [Fixing email deep links in a multi-tenant app with custom domains](/posts/hybrid-wan-ops-tenant-links/)

Project hub: [Hybrid WAN ops platform](/projects/hybrid-network-ops/)
