---
title: "Who we were talking to, and how we reached them"
date: 2025-08-11 10:00:00 +0200
categories: [Learning, Datacents]
tags: [machine-learning, data-science, shap, explainability, ux]
project: datacents-p2p-lending
series: datacents
image:
  path: /assets/img/og/datacents-dashboard.jpg
  thumb: /assets/img/thumbs/datacents-dashboard.webp
  alt: "DataCents default risk dashboard"
author: dadishimwe
permalink: /posts/datacents-comms-and-pitch/
summary: >-
  Milestone 4–5 bridge: risk personas, the DataCents dashboard, LinkedIn-shaped outreach, and a pitch that had to fit in minutes.
---

After the models, the collaborative project asks a different question: *who is this for, and what should they do?* Milestone 4 (late July–mid August) forced us to stop writing for ourselves. Milestone 5’s pitch window was already visible on the calendar.

## Audience

We aimed at decision-makers in fintech lending — people who live in portfolio loss, model governance, and “can we ship this?” We sketched two personas:

1. **Risk & compliance leaders** — literate in AUC and skeptical of black boxes; short on time; need interpretability and a plausible ROI story.  
2. **Technology / implementation leaders** — care about stack, reproducibility, and whether a GitHub repo survives due diligence.

What we wanted them to **learn**: interest rate, grade, FICO, and DTI-style drivers show up clearly; the model is explainable with SHAP; state-level risk was an extra cut we found useful. What we wanted them to **do**: open a conversation with a data science or credit-risk team — not “replace your underwriting tomorrow.”

That ambition was deliberately soft. We were an ET cohort with public data, not a vendor with a contract.

## The artifact

Primary artifact: an interactive **[DataCents Default Risk Dashboard](https://datacents2.vercel.app/)** — enter loan-ish inputs, get a risk read, and see explanation-style risk factors instead of a naked score. Around it: the public [GitHub repo](https://github.com/MIT-Emerging-Talent/ET6-CDSP-group-15-repo), a project site, and eventually a short Canva pitch deck.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/datacents/dashboard-home.webp" alt="DataCents project site home" width="1600" height="1206" loading="eager" decoding="async">
  <figcaption>Project site home — the hub we pointed outreach toward</figcaption>
</figure>
<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/datacents/dashboard-risk.webp" alt="DataCents risk assessment dashboard UI" width="1600" height="1206" loading="lazy" decoding="async">
  <figcaption>Risk Assessment tab — sliders for amount, rate, credit score, DTI; demo probability output</figcaption>
</figure>

Why a dashboard instead of only a PDF? Our retros kept repeating the same lesson: **visuals beat tables**. SHAP plots carried more of the story than another metrics slide. A live tool also matches what risk people do — poke assumptions — better than a static report.

Outreach plan (documented under `5_communication_strategy/`): treat the site/dashboard as the hub, share concise findings in professional networks, then soft LinkedIn touches. We did not publish private contacts or partner-only data. Lending Club’s public history was the only fuel.

## Pitch constraints as a feature

The final presentation format was brutal on purpose: on the order of a **~2.5-minute / tightly slide-limited** pitch. That constraint did more for our narrative than another week of feature engineering. We had to drop appendix culture, pick one through-line (default risk → explainable model → try the tool), and rehearse.

Peer review with another group helped catch places where we still spoke “notebook” instead of “stakeholder.” What we hoped listeners would take away: P2P default is partially predictable, the drivers are inspectable, and uncertainty is part of the product — not a footnote.

Next: pitch day itself, what broke in rehearsal, and the lessons I am still carrying.

---

**Previous:** [Analysis, model, and SHAP](/posts/datacents-analysis-model-shap/)

**Next:** [Pitch day & lessons](/posts/datacents-pitch-day-and-lessons/)
