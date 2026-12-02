"""Frozen national rule: predict a Democratic House majority iff the pre-cutoff generic-ballot margin (D-R) > 0.
No fitted parameters, no thresholds tuned. Inputs: dataset column gb_margin (cutoff = day before election).
Usage: python national_rule_check.py midterm_dataset_v3.csv"""
import sys, hashlib, pandas as pd
p=sys.argv[1]; d=pd.read_csv(p,low_memory=False)
gb=d.groupby('year').gb_margin.first()
# Actual House control after each election (public record, 1996-2022); 2026 graded separately below.
control={1996:'R',1998:'R',2000:'R',2002:'R',2004:'R',2006:'D',2008:'D',2010:'R',2012:'R',2014:'R',2016:'R',2018:'D',2020:'D',2022:'R'}
r=pd.DataFrame({'gb_margin':gb.reindex(list(control)),'actual':pd.Series(control)})
r['rule']=r.gb_margin.gt(0).map({True:'D',False:'R'}); r['correct']=r.rule==r.actual; r['midterm']=r.index%4==2
print('SHA256 of dataset:',hashlib.sha256(open(p,'rb').read()).hexdigest())
print(r.round(2).to_string())
print('\nMidterms 1998-2022 correct: %d/%d' % (r[r.midterm].correct.sum(), r.midterm.sum()))
print('All elections 1996-2022 correct: %d/%d' % (r.correct.sum(), len(r)))
g26=gb[2026]; print('\n2026 input gb_margin (RCP avg thru 2026-10-30):',g26,'-> rule predicts:', 'D' if g26>0 else 'R')
