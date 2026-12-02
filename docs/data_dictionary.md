# midterm_dataset_clean.csv (v2) — data dictionary

Rows: 10,872 = 1978–2024 district-years (outcomes known) + 435 rows for 2026 (`split = predict_2026`, TARGET blank).
Cutoff: day before each election (2026: 2026-11-02). Never use columns prefixed `outcome_`, `rawsameyear_`, `raw_`.

## What is new in v2
| Group | Columns | Coverage | Source / caveat |
|---|---|---|---|
| District partisan lean | pres_margin_lastpres, pres_dem2p_lastpres, pres_margin_centered, lean_party_D, prior_party_vs_lean_mismatch, pres_year_used, pres_map_quality | 1994–2020 | Presidential vote by congressional district 1992–2016 (politicaldata package). Rows have duplicate maps without labels; I pick the row by a map-era rule (validated: lean predicts outcomes with AUC 0.88–0.99 every year). `pres_map_quality` = exact / rule_of_N. |
| Generic ballot | gb_margin (D–R), gb_pres_party, pres_lean_x_gb, gb_source | 1996–2022, 2026 | 538 historical model (1996–2016, 2020); RealClearPolitics averages for 2018, 2022 and 2026. **Mixed methodologies**. 2024 not found (blank). 2026 = RCP D+8.9 through 2026-10-30 (ElectionsUSA D+8.0, Rasmussen D+6 for reference). |
| Readiness flag | model_ready_lean_gb | 1 where lean + generic ballot + prior-cycle history all exist (6,483 rows after the Downballot merge, 5,622 before) | |

## Still MISSING (rows blank)
- **2022, 2024, 2026 district presidential lean.** The Downballot published 2020 (on 2022 and 2024 lines) and 2024 (on the 2026 lines, including all new maps). Their tables are JavaScript embeds I could not read. Fill `pres_by_district_TEMPLATE_2022_2024_2026.csv` and run `add_downballot_presidential.py`. Without this, 2026 rows cannot use the lean features, which is the strongest part of the model.
- Presidential approval, incumbent-running/retirement flags, campaign finance, candidate quality, expert ratings.
- 2026 macro values (see `macro_2026_template.csv`).

## Carried over from v1
Lag features (prior winner party/share/tenure, state and national seat share, president-party interactions, reapportionment, decade-redraw flag), prior-cycle CES (`ces_*_lag1`), macro columns (FRED, gaps before 1992/1998/2010), cleaning fixes (ME-2 2022, FL-24 2016, degenerate CES state-years).

## 2026 map status (`map_changed_2026`)
1 = new map reported for 2026 (CA, FL, LA, MO, NC, OH, TN, TX, UT); 2 = unverified (AL, SC, VA, MD); 0 = unchanged. The Downballot reports 10 states with new maps, so one of the "2" states may belong in group 1. Verify before use. In group 1 and 2 states, prior-cycle district history (lag features) is not geographically comparable.

## Validation (expanding window, test midterms 2002/06/10/14/18, train on all earlier years since 1994)
| Model | Accuracy | Brier | Flips caught | Avg seat-count error |
|---|---|---|---|---|
| Same party as last time | 90.2% | 0.090 | 0% | 30.6 |
| Logistic regression: lean + history + generic ballot | 91.2% | 0.068 | 17.5% (100% precision) | 20.6 |
