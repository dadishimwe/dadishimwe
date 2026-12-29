---
title: "Guardrails for an AI ops assistant: tools, proposals, and chat surfaces"
date: 2025-10-20 10:00:00 +0200
categories: [Current Career, AI]
tags: [ai, vigil, orchestration, slack, security]
project: hybrid-network-ops
series: vigil
mermaid: true
author: dadishimwe
permalink: /posts/vigil-tools-and-guardrails/
summary: >-
  How Vigil reaches fleet and ticket tools safely — proposals, scopes, and chat/Slack surfaces without leaking tenants.
---

An orchestration layer earns trust the same way a junior NOC hire does: clear permissions, no surprise writes, and a paper trail.

## Tools

Vigil exposes a small set of tools aligned with platform capabilities — for example:

- Look up devices or service lines in the current tenant scope  
- Read ticket threads the caller can already see  
- Draft a ticket comment or status change as a **proposal**

Tools return structured results. The model narrates; it does not invent inventory IDs.

## Guardrails

```mermaid
flowchart TB
  call[Tool call] --> scope[Tenant and RBAC scope check]
  scope -->|deny| stop[Refuse with reason]
  scope -->|allow read| data[Return scoped data]
  scope -->|allow write intent| prop[Create proposal]
  prop --> human[Human or policy confirm]
  human --> commit[Platform API commit]
```

Practices that mattered:

1. **Read vs write.** Reads can be freer inside scope; writes go through proposals or explicit confirmations.  
2. **Same tenancy helper as the web app.** The assistant service does not parse hostnames ad hoc.  
3. **Labeled automation.** When Vigil or jobs post into tickets, authorship stays machine-visible.  
4. **Prompt injection awareness.** Tool output is data, not new system instructions.

## Surfaces

- **In-app assistant** — full-page or panel chat for reseller/platform operators  
- **Slack (or similar)** — channel pilots where ops already lives, with stricter command shapes  

Both surfaces authenticate as a real user (or bot identity with mapped scopes). There is no “god mode” key that skips company boundaries for convenience.

## Failure modes

- Model asks for a tool outside scope → refuse  
- Provider data stale → say so; do not hallucinate green  
- Ambiguous company match → ask; do not guess  

Next: how the assistant service sits next to the Flask app and APIs.

---

**Previous:** [What Vigil is: an AI assistant for network operations](/posts/vigil-what-it-is/)

**Next:** [Vigil architecture: an AI assistant beside the ops platform](/posts/vigil-architecture/)
