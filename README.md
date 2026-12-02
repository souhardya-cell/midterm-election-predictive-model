\# U.S. Midterm Election Predictive Model



A data-driven research project for forecasting U.S. House midterm elections at the congressional-district level and aggregating district probabilities into a national House-control forecast.



\## Research Objective



The project investigates how early a U.S. House midterm election outcome can be forecast using information that would have been available before Election Day.



The primary national target is House control:



\- Democratic control: Democrats reach 218+ seats

\- Republican control: Republicans reach 218+ seats

\- Other: Neither party reaches 218 seats



The forecasting cutoff is defined as the end of the day before Election Day.



\## Data



The project combines historical U.S. House election results with political, structural, presidential, and macroeconomic features.



Primary sources investigated include:



\- MEDSL — historical U.S. House election results

\- CES — Cooperative Election Study political features

\- FRED / ALFRED — macroeconomic indicators

\- Presidential district results — district-level presidential lean

\- GDELT — historical news/event features

\- FEC — campaign-finance data, investigated but excluded from the final core model



\## Modeling Approach



The primary district-level model is logistic regression using:



Median imputation → StandardScaler → Logistic Regression



\### District features



\- Previous presidential district margin

\- Previous House Democratic win indicator

\- Two-election lagged Democratic win indicator

\- Three-election lagged Democratic win indicator

\- Previous winner vote-share margin

\- Previous winner tenure



\### National context



\- Presidential party

\- Lagged national Democratic House seat share



\### Structural context



\- Reapportionment indicator



Historical validation uses Leave-One-Election-Year-Out validation so that each historical election is evaluated without training on that election's outcomes.



\## Timeline Forecasting



The project evaluates forecast availability at multiple historical horizons:



\- T−365 days

\- T−270 days

\- T−180 days

\- T−90 days

\- T−60 days

\- T−30 days

\- T−14 days

\- T−7 days

\- T−1 day



The conservative timeline analysis demonstrates that most of the model's historical predictive information is already available approximately one year before Election Day.



At T−180, the historical hard House-control accuracy reaches 20/24 elections (83.33%).



The timeline also evaluates expected seats by summing district-level Democratic probabilities rather than converting every probability immediately into a hard district winner.



\## 2026 Retrospective Evaluation



The 2026 election is treated strictly as a retrospective evaluation.



The 2026 election outcome is not used for model fitting, feature selection, or threshold selection.



The frozen evaluation snapshot used by the project recorded:



\- Democratic seats: 257

\- Republican seats: 162

\- Uncalled: 16

\- Decided: 419 / 435

\- Actual House control: Democratic



The final district model's hard classification predicted Republican control, while its expected-seat aggregation predicted Democratic control.



The documented generic-ballot national baseline also predicted Democratic control.



\## Research Integrity



The final specification was selected after the 2026 miss was observed; 2026 targets were not used in fitting.



The project therefore distinguishes between:



1\. Model development and historical validation

2\. The frozen 2026 retrospective evaluation

3\. Post-election analysis of model behavior



2026 results are never treated as training data.



\## Repository Structure



```text

midterm-election-predictive-model/

├── notebooks/

├── data/

├── src/

├── results/

├── docs/

├── README.md

├── requirements.txt

└── .gitignore

