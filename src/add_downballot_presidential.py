"""Fill district presidential lean for 2022/2024/2026 rows.
Usage: python add_downballot_presidential.py filled_template.csv midterm_dataset_clean.csv out.csv
Template rows: year (election year whose map applies), state_po, district (0 = at-large),
pres_year (2020 for 2022 & 2024 maps, 2024 for 2026 maps), pres_dem_votes, pres_rep_votes.
Source: The Downballot — 2020 results on 2022 lines; 2020 & 2024 results on 2024 lines;
2024 results on 2026 lines (all 435 districts incl. new maps)."""
import sys, pandas as pd, numpy as np
t=pd.read_csv(sys.argv[1]); d=pd.read_csv(sys.argv[2])
t=t.dropna(subset=['pres_dem_votes','pres_rep_votes'])
t['_m']=(t.pres_dem_votes-t.pres_rep_votes)/(t.pres_dem_votes+t.pres_rep_votes+0)  # two-party margin
t['_s']=t.pres_dem_votes/(t.pres_dem_votes+t.pres_rep_votes)
t['_tot']=t.pres_dem_votes+t.pres_rep_votes
k=['year','state_po','district']
d=d.merge(t[k+['_m','_s','pres_year']].rename(columns={'pres_year':'_py'}),on=k,how='left')
f=d._m.notna()
# keep scale consistent with 1992-2016 file: (dem share - rep share) of total vote; two-party margin is a close proxy
d.loc[f,'pres_margin_lastpres']=d._m[f]; d.loc[f,'pres_dem2p_lastpres']=d._s[f]
d.loc[f,'pres_year_used']=d._py[f]; d.loc[f,'pres_map_quality']='downballot_exact'
d['pres_margin_centered']=d.pres_margin_lastpres-d.groupby('year').pres_margin_lastpres.transform('median')
d['lean_party_D']=np.where(d.pres_margin_lastpres.notna(),(d.pres_margin_lastpres>0).astype(float),np.nan)
d['prior_party_vs_lean_mismatch']=np.where(d.lean_party_D.notna()&d.y_dem_win_lag1.notna(),(d.lean_party_D!=d.y_dem_win_lag1).astype(float),np.nan)
d['pres_lean_x_gb']=d.pres_margin_lastpres*d.gb_margin
d['model_ready_lean_gb']=(d.pres_margin_lastpres.notna()&d.gb_margin.notna()&d.y_dem_win_lag1.notna()).astype(int)
d.drop(columns=['_m','_s','_py']).to_csv(sys.argv[3],index=False); print('filled rows:',int(f.sum()))
