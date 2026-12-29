---
title: "What the data taught us (analysis, XGBoost, and SHAP)"
date: 2025-07-21 10:00:00 +0200
categories: [Learning, Datacents]
tags: [machine-learning, xgboost, shap, explainability, credit-risk, fintech, python, scikit-learn]
project: datacents-p2p-lending
series: datacents
image:
  path: /assets/img/og/datacents-shap.jpg
  thumb: /assets/img/thumbs/datacents-shap.webp
  alt: "SHAP summary plot of Lending Club default predictors"
author: dadishimwe
permalink: /posts/datacents-analysis-model-shap/
summary: >-
  Binary default classifiers, imbalance handling, ~0.72 ROC AUC, SHAP drivers — and the failure modes that still matter.
---

Milestone 3 (July 2025): match method to question, report uncertainty, ask *how could I be wrong?* Pipeline detail lives in [`4_data_analysis/`](https://github.com/MIT-Emerging-Talent/ET6-CDSP-group-15-repo/tree/main/4_data_analysis); this is the compressed technical narrative.

## Setup

- **Task:** binary classification on resolved loans (`is_default`)  
- **Imbalance:** `class_weight="balanced"` / XGBoost `scale_pos_weight`; parallel notebook also tried **majority downsampling**  
- **Models:** logistic regression, random forest, XGBoost  
- **Tuning:** `RandomizedSearchCV` on ROC-AUC for XGBoost → `xgb_final_model.pkl`  
- **Metrics:** ROC-AUC (ranking), plus precision / recall / F1 **on the default class**, confusion matrices, PR curves  

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/datacents/fico_range_low_hist.webp" alt="FICO low-range histogram" width="1400" height="700" loading="eager" decoding="async">
  <figcaption>FICO mass sits mid-range — defaults concentrate in the left tail</figcaption>
</figure>

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/datacents/dti_hist.webp" alt="Debt-to-income histogram" width="1400" height="700" loading="lazy" decoding="async">
  <figcaption>DTI — leverage signal that survived feature reduction</figcaption>
</figure>

## Results (test set)

| Model | ROC AUC | Prec (def) | Rec (def) | F1 (def) |
|-------|:-------:|:----------:|:---------:|:--------:|
| **XGBoost** | **0.72** | 0.32 | 0.67 | 0.44 |
| Logistic Regression | 0.71 | 0.31 | 0.67 | 0.43 |
| Random Forest | 0.71 | 0.55 | 0.06 | 0.10 |

Reading the table: AUC says “decent ranking.” Precision ~0.3 at that recall says a hard threshold still floods reviewers with false positives. RF’s high precision / near-zero recall is a useless operating point for catching defaults. We kept XGBoost as the primary artifact because it matched logistic on recall while staying usable for SHAP.

## SHAP: what moved the score

TreeSHAP on the tuned XGBoost (test rows):

| Direction toward default | Typical pattern |
|--------------------------|-----------------|
| `int_rate` ↑ | Strongest push |
| Worse `grade` / sub-grade | Platform risk label |
| Lower FICO | Expected |
| Higher `dti`, lower `annual_inc`, larger `loan_amnt` | Leverage / size |

Comforting and suspicious: rate and grade already compress underwriting. A model that “discovers” them may partly rediscover policy. Retros also kept **state** after we nearly dropped geography; raw address fields added little.

<figure class="post-figure post-figure--landscape">
  <img src="/assets/img/posts/datacents/shap_summary_plot.webp" alt="SHAP summary plot showing feature impact on default prediction" width="1191" height="811" loading="lazy" decoding="async">
  <figcaption>SHAP summary — red = high feature value; x-axis = impact on predicted default</figcaption>
</figure>

## How could we be wrong?

1. **Temporal shift** — 2007–2018 ≠ post-COVID underwriting.  
2. **Leakage / tautology** — predicting default from price and grade.  
3. **Threshold ≠ AUC** — low default precision breaks naïve cutoffs.  
4. **Selection bias** — accepted-only sample.  
5. **Dead ends** — over-broad demographics, blockchain side-quests, “more columns” without hypotheses.

Middling, explainable ranking is a valid result. Production risk infrastructure would be the overclaim.

Optional skills background (not this series): the separate regression / neural-net Learning post.

Next: audience, dashboard, and pitch constraints.

---

**Previous:** [Problem + data](/posts/datacents-problem-and-data/)

**Next:** [Communication & pitch](/posts/datacents-comms-and-pitch/)
