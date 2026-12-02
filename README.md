<div align="center">

# 🗳️ U.S. Midterm Election Predictive Model

**A data-driven research project for forecasting U.S. House midterm elections**

District-level prediction • National House control • Historical validation • Forecast timeline

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikit-learn)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)
![Status](https://img.shields.io/badge/Status-Research%20Completed-success)

</div>

---

## 📌 About the Project

This project develops a **data-driven forecasting system for U.S. House midterm elections**, operating at the congressional-district level and aggregating district-level probabilities into a national House-control forecast.

The research focuses on a key question:

> **How early before Election Day can the U.S. House outcome be predicted using information that was genuinely available at that point in time?**

The forecasting cutoff is defined as **the end of the day before Election Day**.

---

## 🎯 Research Objective

The national target is **House control**:

| Outcome | Definition |
|---|---|
| 🔵 Democratic | Democrats reach **218+ seats** |
| 🔴 Republican | Republicans reach **218+ seats** |
| ⚪ Other | Neither party reaches 218 seats |

---

## 🧠 Modeling Approach

The primary district-level model is a **Logistic Regression** pipeline:

**Median Imputation → StandardScaler → Logistic Regression**

**District-level features**

- Previous presidential district margin
- Previous House Democratic win
- Two-election lagged Democratic win
- Three-election lagged Democratic win
- Previous winner vote-share margin
- Previous winner tenure

**National context**

- Presidential party
- Lagged national Democratic House seat share

**Structural context**

- Reapportionment indicator

Historical model performance is evaluated using **Leave-One-Election-Year-Out validation**, ensuring that each historical election is evaluated without training on that election's outcomes.

---

## ⏱️ Forecast Timeline

The project evaluates how much predictive information is available at different points before Election Day.

| Forecast Horizon | Meaning |
|---|---|
| **T−365** | 1 year before Election Day |
| **T−270** | ~9 months before |
| **T−180** | ~6 months before |
| **T−90** | ~3 months before |
| **T−60** | ~2 months before |
| **T−30** | ~1 month before |
| **T−14** | 2 weeks before |
| **T−7** | 1 week before |
| **T−1** | Day before Election Day |

The conservative timeline analysis found that most of the model's historical predictive information is already available well before Election Day.

**Historical hard House-control accuracy at T−180:**

> **20 / 24 elections — 83.33%**

---

## 📊 2026 Retrospective Evaluation

The 2026 election is treated strictly as a **retrospective evaluation**.

The 2026 result was **not used for model fitting, feature selection, or threshold selection**.

### Frozen Evaluation Snapshot

| Metric | Result |
|---|---:|
| Democratic seats | **257** |
| Republican seats | **162** |
| Uncalled | **16** |
| Decided | **419 / 435** |
| Actual House control | **Democratic** |

### Forecast Comparison

| Forecast | Predicted Control |
|---|---|
| Final district model — hard classification | 🔴 Republican |
| Final district model — expected seats | 🔵 Democratic |
| Generic-ballot national baseline | 🔵 Democratic |
| **Actual 2026 result** | **🔵 Democratic** |

The expected-seat approach sums district-level Democratic probabilities rather than immediately converting every district probability into a hard winner.

---

## 🔬 Data Sources

The project investigated multiple sources across election results, political data, economics, presidential results, and news/event data.

| Source | Role | Status |
|---|---|---|
| **MEDSL** | Historical House election results | ✅ Used |
| **CES** | Political/public opinion features | 🔎 Audited |
| **FRED / ALFRED** | Macroeconomic indicators | ✅ Used |
| **Presidential district results** | District-level presidential lean | ✅ Used |
| **GDELT** | Historical news/event features | 🔎 Audited |
| **FEC** | Campaign-finance data | ❌ Excluded from final core |

The repository retains source-audit notebooks so the decisions surrounding these datasets can be inspected.

---

## 🛡️ Research Integrity

The project explicitly separates:

**Model development & historical validation**

↓

**Frozen 2026 retrospective evaluation**

↓

**Post-election analysis**

The 2026 outcome is **never treated as training data**.

> **The final specification was selected after the 2026 miss was observed; 2026 targets were not used in fitting.**

This distinction is important when interpreting the retrospective 2026 results.

---

## 📁 Repository Structure

```text
midterm-election-predictive-model/
│
├── 📓 notebooks/
│   ├── CES_Source_Audit.ipynb
│   ├── FEC_Source_Audit.ipynb
│   ├── Final_Model_+_Timeline.ipynb
│   ├── FRED_ALFRED_Source_Audit.ipynb
│   ├── GDELT_Source_Audit.ipynb
│   ├── MEDSL_Source_Audit.ipynb
│   └── US_House_Midterm_Forecast_Final_Model.ipynb
│
├── 📊 data/
│   ├── midterm_dataset_clean.csv
│   └── pres_by_district_2022_2024_2026.csv
│
├── ⚙️ src/
│   └── add_downballot_presidential.py
│
├── 📈 results/
│   ├── frozen_prediction_record.md
│   ├── Guide Training a US House Midterm Forecast Model.pdf
│   ├── national_rule_check.py
│   └── pres_by_district_FILLED_corrected.csv
│
├── 📚 docs/
│   ├── US Election Forecasting Documentation.pdf
│   └── data_dictionary.md
│
├── README.md
├── requirements.txt
└── .gitignore
