---
title: "Sending ticket emails from Celery workers without a Flask login session"
date: 2025-11-18 10:00:00 +0200
categories: [Current Career, Hybrid Network Ops]
tags: [networking, python, celery, flask, automation, devops]
project: hybrid-network-ops
series: hybrid-network-ops
mermaid: true
author: dadishimwe
permalink: /posts/hybrid-wan-ops-outbound-email/
summary: >-
  Ticket-created mail via Graph/SMTP: ops inbox recipients, Celery without a login session, and why branded HTML became a plain fallback.
---

When a company portal user opens a ticket, reseller ops should hear about it without living in the console all day. That sounds like “send an email.” In a multi-tenant Flask app with Celery and Microsoft Graph, it became a lesson about **who**, **where**, and **how HTML is rendered**.

## The path

```mermaid
flowchart LR
  client[Company portal create] --> api[Ticket API]
  api --> db[(PostgreSQL)]
  api --> q[Celery critical queue]
  q --> worker[Worker]
  worker --> build[Resolve recipients and HTML]
  build --> graph[Graph or SMTP]
  graph --> inbox[Ops inbox]
```

Only **client-authored** creates enqueue the notify. Staff creating a ticket from the reseller UI already know they opened it — blasting mail there is noise.

## Who should receive it

The first fallback was generous: every active staff user with ticket view permission (capped). On a busy reseller that is an Outlook “To” blast.

Better rule:

1. Explicit `ticket_notify_emails` on the tenant mail config, if set  
2. Else the configured send-as address (`graph_from_email` or SMTP from)  
3. Plus department lead/members and assignee **when present**  
4. Never invent a staff directory  

Client-created tickets usually have **no assignee** yet. They may have a **department** if keyword routing matched. So the common case is: one shared ops mailbox.

## What broke: branded body → plain stub

Delivery logs said `sent` via Graph. The inbox showed a three-line message: “New ticket … Open ticket.” The rich Jinja template had crashed inside the worker.

Root cause: Flask `render_template` runs **context processors** that assume a web request and a Flask-Login user. In Celery, `current_user` can be `None`. The processor blew up; the send path caught it and used a last-resort HTML string.

```mermaid
flowchart TB
  render[render_template] --> ctx[Context processors]
  ctx --> login[Expect authenticated user]
  login -->|worker| boom[AttributeError]
  boom --> fallback[Plain HTML stub]
  fallback --> graph[Graph still sends]
```

## How we fixed the thinking

- Render email templates through the Jinja environment **directly** (pass brand color, logo URL, ticket fields) so processors never run.  
- Harden auth/context helpers so “no user” is empty context, not a crash, for any other template that still goes through Flask.  
- Keep a plain fallback — but treat template failure as a **bug**, not an acceptable UX.  
- Absolute logo URLs must use the **tenant public host**, not a relative `/uploads/...` path that Outlook cannot fetch.

Conceptual shape:

```text
html = jinja_env.get_template("emails/ticket_created.html").render(
    brand_name=..., primary_color=..., logo_url=absolute(...),
    ticket=..., deep_link=..., ...
)
# not: flask.render_template(...)  # pulls request/login processors
```

## Before / after (human view)

| | Before (fallback) | After (intended) |
|--|-------------------|------------------|
| Header | None | Brand color / logo |
| Body | Two sentences | Company, submitter, priority, summary |
| CTA | Lonely link | Branded button + raw URL backup |
| Subject | Generic product tag | `[Brand] New ticket T-… — Company` |

## Habits

- Log `ticket_email template failed` as loudly as transport failures.  
- Outbound email logs (category `ticket_created`) are the source of truth when someone says “I never got it.”  
- Graph success ≠ humans noticed a plain stub.

---

**Previous:** [Lessons from shipping a network ops platform under pressure](/posts/hybrid-wan-ops-lessons/)

**Next:** [Fixing email deep links in a multi-tenant app with custom domains](/posts/hybrid-wan-ops-tenant-links/)
