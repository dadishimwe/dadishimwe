---
title: DataCents — P2P Default Prediction
slug: datacents-p2p-lending
layout: project
status: shipped
year: 2025
role: Co-author & ML engineer (Group 15, MIT Emerging Talent)
summary: Collaborative ET research on P2P credit risk — 2M+ Lending Club loans, XGBoost (~0.72 ROC AUC), and a SHAP explainability dashboard.
stack: [python, xgboost, pandas, shap, scikit-learn, machine-learning]
cover: /assets/img/posts/datacents/dashboard-risk.webp
hide_cover: true
repo: https://github.com/MIT-Emerging-Talent/ET6-CDSP-group-15-repo
demo: https://datacents2.vercel.app/
image:
  path: /assets/img/og/datacents-cover.jpg
  alt: "DataCents logo"
featured: true
featured_order: 4
category: Learning
---

DataCents was our MIT Emerging Talent Collaborative Data Science Project (ET6, Group 15): six of us studying which borrower and loan traits best predict default on U.S. peer-to-peer platforms, using public Lending Club history (2007–2018) and models we could explain beyond a single score.

<div class="project-shots">
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/datacents/dashboard-risk.webp" alt="DataCents default risk dashboard" width="1600" height="1206" loading="eager" decoding="async">
    <figcaption>Interactive risk dashboard — loan inputs, default probability, and risk framing</figcaption>
  </figure>
  <figure class="post-figure post-figure--landscape">
    <img src="/assets/img/posts/datacents/shap_summary_plot.webp" alt="SHAP summary plot for XGBoost default model" width="1191" height="811" loading="lazy" decoding="async">
    <figcaption>SHAP summary — top drivers of predicted default on the test set</figcaption>
  </figure>
</div>

## Team

Everyone moved across research, data, modeling, docs, and presentation. Links are GitHub · LinkedIn (public profiles).

| | Member | Often in the mix on… | Links |
|---|--------|----------------------|-------|
| <img src="/assets/img/posts/datacents/team/dadi.webp" alt="Dadi Ishimwe" width="48" height="48" style="border-radius:50%"> | **Dadi Ishimwe** | Exploration, prep, README, product | [GitHub](https://github.com/dadishimwe) · [LinkedIn](https://www.linkedin.com/in/dadi-ishimwe-473a50275) |
| <img src="/assets/img/posts/datacents/team/madiha.webp" alt="Madiha Malikzada" width="48" height="48" style="border-radius:50%"> | **Madiha Malikzada** | Datasets, cleaning, features | [GitHub](https://github.com/MadiMalik) · [LinkedIn](https://linkedin.com/in/madiha-malik) |
| <img src="/assets/img/posts/datacents/team/charm.webp" alt="Myint Myat Zaw" width="48" height="48" style="border-radius:50%"> | **Myint Myat Zaw** | Collaboration docs, datasets, modeling | [GitHub](https://github.com/MyatCharm) · [LinkedIn](https://linkedin.com/in/myintmyatzaw) |
| <img src="/assets/img/posts/datacents/team/noorelsalam.webp" alt="Noorelsalam Almakki" width="48" height="48" style="border-radius:50%"> | **Noorelsalam Almakki** | Exploration, visuals, analysis write-ups | [GitHub](https://github.com/NoorelsalamAlmakki) · [LinkedIn](https://linkedin.com/in/noorelsalamalmakki) |
| <img src="/assets/img/posts/datacents/team/alhassen.webp" alt="Al-Hassen Sabeeh" width="48" height="48" style="border-radius:50%"> | **Al-Hassen Sabeeh** | Datasets, exploration, domain sources | [GitHub](https://github.com/AlhassenSabeeh) · [LinkedIn](https://linkedin.com/in/al-hassen-sabeeh-6a2156291) |
| <img src="/assets/img/posts/datacents/team/ahmed.webp" alt="Ahmed Hussein" width="48" height="48" style="border-radius:50%"> | **Ahmed Hussein** | Early README and domain framing | [GitHub](https://github.com/AhmedKhalifa7) · [LinkedIn](https://linkedin.com/in/ahmed-khalifa-alnaem) |

## Mentors / instructors

<img src="/assets/img/posts/datacents/team/evan.webp" alt="Evan Cole" width="48" height="48" style="border-radius:50%; vertical-align:middle; margin-right:0.5rem"> **[Evan Cole](https://github.com/colevandersWands)** ([LinkedIn](https://linkedin.com/in/evan-cole)) — project guidance (scoping, collaboration, deliverable structure)

## Outcomes

- **2M+** Lending Club accepted loans; resolved outcomes only for supervised labels  
- **XGBoost ~0.72 ROC AUC** (logistic / RF ≈ 0.71); default-class recall ≈ 0.67, precision ≈ 0.32  
- SHAP drivers: interest rate, grade, FICO, DTI, income, loan amount  
- Interactive **[dashboard](https://datacents2.vercel.app/)** + short final pitch

## Stack

Python · pandas · scikit-learn · XGBoost · SHAP · Jupyter · GitHub workflow

## Links

- [GitHub repository](https://github.com/MIT-Emerging-Talent/ET6-CDSP-group-15-repo)
- [Default risk dashboard](https://datacents2.vercel.app/)
- [Final pitch (Canva)](https://www.canva.com/design/DAGwtzrspqc/Bi-81IuO_PaoizWjurkDOw/view)
- Project site: [dadishimwe.github.io/datacents](https://dadishimwe.github.io/datacents/)

## How to read the series

Posts use `series: datacents` (oldest → newest under Related posts):

1. [Where DataCents began](/posts/datacents-where-it-began/)
2. [Shoutout — team & mentors](/posts/datacents-team-and-mentors/)
3. [Problem + data](/posts/datacents-problem-and-data/)
4. [Analysis, model, and SHAP](/posts/datacents-analysis-model-shap/)
5. [Communication & pitch](/posts/datacents-comms-and-pitch/)
6. [Pitch day & lessons](/posts/datacents-pitch-day-and-lessons/)

The older regression / neural-net tutorial under Learning is background reading only — not part of this narrative.
