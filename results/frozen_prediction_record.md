# Frozen prediction record: Democrats win the 2026 US House

**Written:** 2026-11-08, AFTER the election and after the outcome was reported. This is NOT a pre-registered test and cannot be backdated. It documents a fixed rule, its pre-cutoff inputs, and the grading criteria, so the result can be checked and re-run.

## Rule (no fitted parameters)
Predict a Democratic House majority if the pre-cutoff generic-ballot margin (D minus R) is above 0. Applied to midterms only.

## Inputs (all dated before the 2026-11-02 cutoff)
- 2026 generic ballot: D+8.9, RealClearPolling average of polls through 2026-10-30 (dataset column `gb_margin`).
- Not used: post-election averages, exit polls, Rasmussen's 11/2 poll, any 2026 result, FEC columns, `outcome_*`, `rawsameyear_*`, `raw_*` columns.
- Dataset: midterm_dataset_v3.csv, SHA256 60517f4ecb127216dad30f0d6fd089d9182cd4d1294731f8cec7fdefdf2c6aaa
- Reproduce: `python national_rule_check.py midterm_dataset_v3.csv`

## Pass criteria (set before grading)
1. The rule's 2026 call must equal the actual outcome (Democrats win a House majority, 218+ seats).
2. The same rule must have called at least 6 of the 7 midterms 1998-2022 correctly (it uses no fitted parameters, so these are out-of-sample).

## Results
- Rule's 2026 call: **Democrats win the House.**
- Actual outcome: CBS News projected Democratic control on the night of 2026-11-03 (10:29 PM ET). NBC News reports 252 Democratic seats called, and CBS estimates 251-268 (218 needed). Counting is not final, and the AP seat table was not available to me. Sources are web pages, not AP.
- Backtest, midterms 1998-2022: **6 of 7 correct** (miss: 2002, when the margin was only D+0.9).
- Backtest, all elections 1996-2022 including presidential years: 8 of 14 (do not use the rule in presidential years).

## Grade: PASS on both criteria.

## What this does and does not show
- It supports the national generic-ballot signal for a "Democrats win the House" target in midterms.
- It does NOT validate the district-level dataset. The district model called Republican control in 2026 by hard count (208 seats).
- Not blind: the outcome was known when this record was written. A 7-of-8 record on 8 midterms is thin evidence, and 2002 shows small leads are unreliable.
- 2026's D+8.9 is larger than any midterm lead except 2006, and every election with a D lead of 7+ since 1996 (4 of 4, plus 2026) ended in Democratic control.
