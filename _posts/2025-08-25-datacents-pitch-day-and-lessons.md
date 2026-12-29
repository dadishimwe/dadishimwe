---
title: "Pitch day & what we’d do differently"
date: 2025-08-25 10:00:00 +0200
categories: [Learning, Datacents]
tags: [machine-learning, data-science, collaboration, explainability]
project: datacents-p2p-lending
series: datacents
image:
  path: /assets/img/og/datacents-home.jpg
  thumb: /assets/img/thumbs/datacents-home.webp
  alt: "DataCents project site"
author: dadishimwe
permalink: /posts/datacents-pitch-day-and-lessons/
summary: >-
  Closing the DataCents arc: the final pitch, an honest retrospective, and personal lessons from a summer of collaborative credit-risk work.
---

Milestone 5 closed the loop: friends, family, ET partners, and a short pitch of the research and communication strategy. For DataCents that meant standing behind the Lending Club analysis, the SHAP story, and the [dashboard](https://datacents2.vercel.app/) — then admitting what we would change if we ran the summer again.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/datacents/shap_summary_plot.webp" alt="SHAP summary used in final storytelling" width="1191" height="811" loading="eager" decoding="async">
  <figcaption>The visual that carried more of the pitch than another metrics table</figcaption>
</figure>

## Pitch day

We divided sections, built cheat sheets, and rehearsed against the clock. Condensing months of work into roughly two and a half minutes is a different skill from tuning XGBoost. What landed: a single narrative (problem → data → model → explain → try the tool) and visuals that did not need a footnote to be understood.

What wobbled: audio/video in rehearsal, last-minute slide consistency, and the eternal live-demo fear. We planned backups for the dashboard and cut fancy animations that could fail under presentation-platform constraints. The [Canva deck](https://www.canva.com/design/DAGwtzrspqc/Bi-81IuO_PaoizWjurkDOw/view) and repo README were the durable trail; the room was the stress test.

## Honest retrospective

**What worked**

- Shipping a public repo with a readable path from domain study to analysis  
- Treating SHAP as communication, not only “MLOps garnish”  
- Peer feedback with other groups before the final cut  
- Time-boxed collaboration sessions when WhatsApp chaos started winning  

**What did not**

- Starting some milestones late (especially early problem-identification stress)  
- Large, infrequent PRs that were hard to review  
- Underestimating cleaning time and rehearsal time  
- Occasional parallel work without sync (feature deletions that surprised teammates)  

**Still true about the science**

- ~0.72 AUC is useful ranking signal, not a crystal ball  
- 2007–2018 data ages; class imbalance never really leaves  
- Next steps we named publicly: earlier-in-lifecycle prediction, fresher or cross-platform data, explicit bias checks  

## What I personally learned

Speaking for my slice of the work: I entered over-indexing on model complexity and metrics. Pitch prep and audience personas pushed me toward **business impact and interpretability** — what a risk lead would open at lunch, not what looks clever in a notebook. I also learned that role specialization only helps when communication is structured; “everyone does everything” without updates is just collision.

The collaboration lessons were as durable as the code: small commits, visible channels over private chat for project decisions, and retros that name stop/continue/start without theater.

## Close

DataCents was six people — [Madiha Malikzada](https://github.com/MadiMalik), [Myint Myat Zaw](https://github.com/MyatCharm), [Noorelsalam Almakki](https://github.com/NoorelsalamAlmakki), [Al-Hassen Sabeeh](https://github.com/AlhassenSabeeh), [Ahmed Hussein](https://github.com/AhmedKhalifa7), and me — plus project guidance from [Evan Cole](https://github.com/colevandersWands). The series on this site is my narrative pass over a shared summer. For the living artifact, use the [project hub](/projects/datacents-p2p-lending/), the [repository](https://github.com/MIT-Emerging-Talent/ET6-CDSP-group-15-repo), and the dashboard.

*End of the DataCents narrative series — related posts stay linked from the project page.*

---

**Previous:** [Communication & pitch](/posts/datacents-comms-and-pitch/)
