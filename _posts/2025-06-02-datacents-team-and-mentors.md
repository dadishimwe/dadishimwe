---
title: "Shoutout: the DataCents team & mentors"
date: 2025-06-02 10:00:00 +0200
categories: [Learning, Datacents]
tags: [machine-learning, data-science, collaboration]
project: datacents-p2p-lending
series: datacents
image:
  path: /assets/img/og/datacents-cover.jpg
  thumb: /assets/img/thumbs/datacents-cover.webp
  alt: "DataCents logo"
author: dadishimwe
permalink: /posts/datacents-team-and-mentors/
summary: >-
  Six teammates and a project guide made DataCents work — collaboration was as much the product as the model.
---

DataCents was never a solo notebook. Six of us in MIT Emerging Talent Group 15 spent a summer arguing about research questions, cleaning Lending Club history, training models, and figuring out how to talk about risk without hiding behind jargon. The XGBoost score and the [dashboard](https://datacents2.vercel.app/) only make sense if you see the people behind them.

Nobody stayed in one lane. Domain study, data prep, modeling, GitHub hygiene, slides — we all touched most of it. What follows is gratitude with a light bias toward where each person’s commits and meeting notes showed up most often, not a claim that anyone “owned” a single role.

## Teammates

### <img src="/assets/img/posts/datacents/team/madiha.webp" alt="Madiha Malikzada" width="56" height="56" style="border-radius:50%; vertical-align:middle; margin-right:0.6rem"> Madiha Malikzada

[GitHub](https://github.com/MadiMalik) · [LinkedIn](https://linkedin.com/in/madiha-malik)

Madiha was often in the thick of the raw Lending Club files — cleaning, documenting, and shaping features so the rest of us were not inventing columns in the dark. She also kept pressure on coordination: task lists, retros, and the unglamorous work of making sure a change in one notebook did not quietly break someone else’s. I learned from her that “I cleaned my part” is not enough; you tell the team before you delete a column they cared about.

### <img src="/assets/img/posts/datacents/team/charm.webp" alt="Myint Myat Zaw" width="56" height="56" style="border-radius:50%; vertical-align:middle; margin-right:0.6rem"> Myint Myat Zaw

[GitHub](https://github.com/MyatCharm) · [LinkedIn](https://linkedin.com/in/myintmyatzaw)

Charm lived across datasets, preparation scripts, and the modeling stretch — including the hyperparameter loops that sit between a baseline and something you can defend in a pitch. He also put real energy into collaboration docs and meeting discipline when the repo risked becoming a chat log with files attached. Working with him reinforced that model choice and communication about who is doing what are the same problem at different zoom levels.

### <img src="/assets/img/posts/datacents/team/noorelsalam.webp" alt="Noorelsalam Almakki" width="56" height="56" style="border-radius:50%; vertical-align:middle; margin-right:0.6rem"> Noorelsalam Almakki

[GitHub](https://github.com/NoorelsalamAlmakki) · [LinkedIn](https://linkedin.com/in/noorelsalamalmakki)

Noorelsalam pushed exploration and visuals hard — the plots and SHAP-facing write-ups that made “interest rate matters” feel obvious instead of buried in a metrics table. She also kept polishing how the README told the story as the analysis changed. From her I took the reminder that framing a figure is part of the analysis, not decoration you add the night before the pitch.

### <img src="/assets/img/posts/datacents/team/alhassen.webp" alt="Al-Hassen Sabeeh" width="56" height="56" style="border-radius:50%; vertical-align:middle; margin-right:0.6rem"> Al-Hassen Sabeeh

[GitHub](https://github.com/AlhassenSabeeh) · [LinkedIn](https://linkedin.com/in/al-hassen-sabeeh-6a2156291)

Al-Hassen showed up strongly in datasets, exploration, and domain sources — the less visible backbone that keeps a repo honest for strangers (and for yourselves three weeks later). He kept pushing for structure: retros, reproducible paths, open-science habits. His insistence that documentation is for future collaborators, not only for grading, is something I still use as a check when I am tempted to “just finish the notebook.”

### <img src="/assets/img/posts/datacents/team/ahmed.webp" alt="Ahmed Hussein" width="56" height="56" style="border-radius:50%; vertical-align:middle; margin-right:0.6rem"> Ahmed Hussein

[GitHub](https://github.com/AhmedKhalifa7) · [LinkedIn](https://linkedin.com/in/ahmed-khalifa-alnaem)

Ahmed helped early when the project was still finding its voice — README clarity and domain framing while we were still bouncing between crypto, BNPL, and credit risk. That early narrowing mattered: without people willing to write the problem down before the data felt clean, we would have stayed in divergent brainstorming longer than the milestones allowed.

### <img src="/assets/img/posts/datacents/team/dadi.webp" alt="Dadi Ishimwe" width="56" height="56" style="border-radius:50%; vertical-align:middle; margin-right:0.6rem"> And me — Dadi Ishimwe

[GitHub](https://github.com/dadishimwe) · [LinkedIn](https://www.linkedin.com/in/dadi-ishimwe-473a50275)

My own trail is all over exploration, prep, README, and the later product/comms side (dashboard, site, audience framing). I care about that slice, but it only worked because the others made the data and the collaboration real. Anything I write in this series as “we” is not a royal we — it is five other people who shipped with me.

## Mentors

### <img src="/assets/img/posts/datacents/team/evan.webp" alt="Evan Cole" width="56" height="56" style="border-radius:50%; vertical-align:middle; margin-right:0.6rem"> Evan Cole

[GitHub](https://github.com/colevandersWands) · [LinkedIn](https://linkedin.com/in/evan-cole)

Evan was our project guide — the person you bring specific questions to after you have already tried to unstick yourselves. Scoping, constraints, group dynamics, and “is this deliverable actually answering the milestone?” were his lane. What I learned from that setup: mentorship works better when you arrive with a list of what you tried, not a vague “we’re stuck.”

## What I learned from them (as a group)

- **Cross-timezone teamwork is a design problem.** Norms, agendas, and small PRs beat heroic WhatsApp dumps.
- **Credit risk is a communication problem as much as a modeling one.** SHAP plots landed with stakeholders faster than ROC tables.
- **You can be wrong in public.** Retrospectives and “how could we be wrong?” kept us from overselling 0.72 AUC as magic.
- **Everyone touching everything is a feature** if you communicate; it is chaos if you do not.

## Thank you

Thank you, Madiha, Charm, Noorelsalam, Al-Hassen, Ahmed, and Evan — for the meetings across time zones, the messy middle of cleaning 2M+ loans, and the push to make risk explainable.

Project hub: [DataCents — P2P Default Prediction](/projects/datacents-p2p-lending/)

---

**Previous:** [Where DataCents began](/posts/datacents-where-it-began/)

**Next:** [Problem + data](/posts/datacents-problem-and-data/)
