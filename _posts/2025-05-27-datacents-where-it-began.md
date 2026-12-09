---
title: "Where DataCents began"
date: 2025-05-27 10:00:00 +0200
categories: [Learning, Datacents]
tags: [machine-learning, data-science, collaboration]
project: datacents-p2p-lending
series: datacents
image:
  path: /assets/img/thumbs/datacents-cover.webp
  alt: "DataCents project cover"
author: dadishimwe
permalink: /posts/datacents-where-it-began/
summary: >-
  From MIT Emerging Talent’s collaborative project to a credit-risk question — what “success” meant before we had a model.
---

Every team project needs a reason to care before it has a dataset. DataCents started as Group 15 in the MIT Emerging Talent Collaborative Data Science Project (ET6): six people, shared milestones from late May through August 2025, and a mandate to pick a real problem we could study with data — then communicate the answer to someone who could act on it.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/datacents/datacents-logo.webp" alt="DataCents logo" width="800" height="630" loading="eager" decoding="async">
  <figcaption>Brand mark we used across the repo and pitch materials</figcaption>
</figure>

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/datacents/datacents-logo-alt.webp" alt="DataCents alternate logo on dark background" width="800" height="742" loading="lazy" decoding="async">
  <figcaption>Dark variant — same mark for slides and night-mode surfaces</figcaption>
</figure>

## Why this program mattered

ET’s collaborative project is not a homework dump. The syllabus walks you through collaboration norms, problem framing, data collection, analysis, communication, and a final pitch. Mentors exist, but they do not hover: you bring specific questions after you have already tried. For me, that structure was the point. I wanted end-to-end practice — research question to artifact — with people who did not share my timezone or my default tools.

Success, early on, was not “hit 0.90 AUC.” It was closer to:

- Stay a team through six milestones without ghosting the repo
- Ask a question data could actually answer
- Be honest about uncertainty when we presented

The model and the [dashboard](https://datacents2.vercel.app/) came later. First we had to decide what world we were modeling.

## Why credit risk / P2P lending

Finance was a natural gravity well for the group. We cared about access to credit, default, and the gap between a borrower who looks fine on paper and a loan that never gets repaid. Peer-to-peer platforms made that tension concrete: investors put money in, platforms score risk, and unpaid loans quietly erode trust in the whole channel.

We did not land on Lending Club on day one. Early brainstorms wandered through cryptocurrency volatility and Buy Now, Pay Later (BNPL). Those threads were real interests — and they hit a hard wall: **public data we could legally use and reproduce**. BNPL surveys and intention datasets could not support the kind of predictive work the milestones asked for. P2P lending, by contrast, had large public loan histories. That constraint — not a sudden love of FICO scores — is why DataCents became a default-prediction project.

## What “success” meant for us

By the end of the summer we wanted something we could show:

1. A clear research question grounded in a domain study  
2. A reproducible path from raw Lending Club files to cleaned features  
3. Models we could compare without pretending the best one was magic  
4. An explanation layer (SHAP) and a communication artifact for non-ML readers  

If we got those, the project worked — even if the ROC curve was only “pretty solid.” Spoiler from the README we eventually shipped: XGBoost landed around **0.72 ROC AUC**. That number is a chapter later. This chapter is the decision to treat credit default as a problem worth six people’s summer.

## Reading this series

Treat DataCents like the Drone 1 arc on this site: one [project hub](/projects/datacents-p2p-lending/), then posts in order. Next is a shoutout to the people who made the collaboration real — teammates and our project guide — before we dig into the research question and the data.

---

**Next:** [Shoutout — the DataCents team & mentors](/posts/datacents-team-and-mentors/)
