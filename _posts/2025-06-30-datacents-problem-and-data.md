---
title: "Problem + data: naming the question and modeling Lending Club"
date: 2025-06-30 10:00:00 +0200
categories: [Learning, Datacents]
tags: [machine-learning, data-science, credit-risk, fintech, python, pandas]
project: datacents-p2p-lending
series: datacents
image:
  path: /assets/img/og/datacents-cover.jpg
  thumb: /assets/img/thumbs/datacents-cover.webp
  alt: "DataCents logo"
author: dadishimwe
permalink: /posts/datacents-problem-and-data/
summary: >-
  Research question, Lending Club schema, label design, leakage risks, and the prep pipeline that made 2M+ loans trainable.
---

June 2025 (Milestones 1–2) is where DataCents stopped being “we care about finance” and became a trainable problem: an actionable research question plus a documented Lending Club slice.

## Research question

> **What are the key borrower and loan characteristics that best predict default risk in peer-to-peer (P2P) lending platforms in the United States?**

Secondary cuts: which classifiers fit resolved loans; how grade, `int_rate`, DTI, income, and term contribute; what a risk reader could *do* with the answer. Stakeholders: investors, platform risk, anyone who needs drivers — not only a score.

We dropped BNPL surveys and crypto brainstorms when **public, reproducible loan-level outcomes** were missing. Constraint stack: six people, time zones, no private partner data → Lending Club accepted loans (2007–2018 Q4) via the public Kaggle mirror.

<figure class="post-figure post-figure--logo">
  <img src="/assets/img/posts/datacents/datacents-logo.webp" alt="DataCents logo" width="160" height="126" loading="eager" decoding="async">
  <figcaption>DataCents — decoding financial patterns</figcaption>
</figure>

## Label and population

| Choice | Detail |
|--------|--------|
| Source | `accepted_2007_to_2018Q4` (accepted applications only) |
| Positive class | `Charged Off` / `Default` → `is_default = 1` |
| Negative class | `Fully Paid` |
| Excluded | Current / late / in-grace — unresolved, would leak future info |
| Split | Stratified train/test (typically 80/20) after cleaning |

Accepted loans are already underwriting-filtered; rejected applicants are a different population. That selection bias is baked into every later AUC.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/datacents/loan_status_binary_bar.webp" alt="Binary loan status counts after filtering" width="1400" height="933" loading="lazy" decoding="async">
  <figcaption>Resolved outcomes only — defaults remain the minority class</figcaption>
</figure>

## Feature view (what we modeled)

After dropping leakage-prone or empty fields and encoding categoricals, the active feature set was on the order of **~20–50** columns (not the full raw 100+), including:

- **Borrower:** `annual_inc`, `emp_length`, FICO range / score fields  
- **Loan:** `loan_amnt`, `term`, `purpose` (top categories + other), `int_rate`, `grade` / sub-grade  
- **Credit history:** earliest credit line → engineered history length, open accounts, delinquencies, `dti`, revolving util/balance  
- **Encoding:** one-hot for home ownership / grade / purpose; binary maps for verification and application type; numeric parse for term and emp length  

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/datacents/correlation_heatmap.webp" alt="Feature correlation heatmap" width="1400" height="1000" loading="lazy" decoding="async">
  <figcaption>Correlation structure after prep — rate, grade, and FICO travel together</figcaption>
</figure>

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/datacents/int_rate_hist.webp" alt="Interest rate distribution" width="1400" height="700" loading="lazy" decoding="async">
  <figcaption>`int_rate` distribution — pricing already encodes risk</figcaption>
</figure>

## Known flaws (design, not footnotes)

1. **Temporal cutoff (2018)** — pre-COVID; regime shift is expected.  
2. **Grade / rate leakage risk** — platform labels and pricing partially *are* the underwriting model; predicting default from them can rediscover policy.  
3. **Class imbalance** — accuracy is a trap; we planned for weighted loss / `scale_pos_weight` and downsampling experiments.  
4. **Kaggle mirror ≠ production feed** — fine for research reproducibility; not a live bureau pull.

Prep scripts and `raw` / `processed` layout live under [`1_datasets/`](https://github.com/MIT-Emerging-Talent/ET6-CDSP-group-15-repo/tree/main/1_datasets) and [`2_data_preparation/`](https://github.com/MIT-Emerging-Talent/ET6-CDSP-group-15-repo/tree/main/2_data_preparation). Cleaning took ~2× the estimate; unfocused EDA burned calendar — time-boxed hypothesis walks fixed that.

Next: classifiers, ~0.72 AUC, SHAP, and *how could we be wrong?*

---

**Previous:** [Shoutout — team & mentors](/posts/datacents-team-and-mentors/)

**Next:** [Analysis, model, and SHAP](/posts/datacents-analysis-model-shap/)
