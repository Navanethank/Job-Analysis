from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu, fisher_exact

ROOT = Path(__file__).resolve().parent
raw = pd.read_csv(ROOT / 'job-board-applications.csv')
print('Raw rows:', len(raw), '\nMissing values:\n', raw.isna().sum())
print('Work modes before cleaning:\n', raw.work_mode.value_counts())
df = raw.drop_duplicates().copy()
assert df.application_id.is_unique
print('Duplicates removed:', len(raw)-len(df))
df['work_mode'] = df.work_mode.str.strip().str.lower().str.replace('-', '_', regex=False)
df['source'] = df.source.fillna('Unknown')
df['applied_on'] = pd.to_datetime(df.applied_on, errors='raise')
assert df.applied_on.between('2026-07-01','2026-09-30').all()
assert df.steps_done.isin(range(5)).all()
assert df.stipend_inr_month.ge(0).all()
assert df.days_to_first_reply.dropna().ge(0).all()
for c in ['shortlisted','interviewed','hired']:
    assert df[c].isin(['yes','no']).all()
    df[c] = df[c].eq('yes')
assert not (df.hired & ~df.interviewed).any()
assert not (df.interviewed & ~df.shortlisted).any()
print('Clean rows:',len(df),'No reply:',df.days_to_first_reply.isna().sum())

def rates(groups, outcome):
    t = df.groupby(groups)[outcome].agg(applications='size', successes='sum')
    t['per_100'] = 100*t.successes/t.applications
    return t

overall = rates('source','hired').sort_values('per_100',ascending=False)
category = rates(['role_category','source'],'hired')
known = category.reset_index().query("source != 'Unknown'")
winners = known.loc[known.groupby('role_category').per_100.idxmax()]
df['completion'] = df.steps_done.eq(4).map({True:'Complete',False:'Incomplete'})
completion = rates('completion','shortlisted')
df['pay'] = df.stipend_inr_month.gt(0).map({True:'Paid',False:'Unpaid'})
reply = df.groupby('pay').days_to_first_reply.agg(applications='size',replied='count',median_days='median',mean_days='mean')
reply['no_reply'] = reply.applications-reply.replied
reply['no_reply_pct'] = 100*reply.no_reply/reply.applications
for name, table in [('source_rates',overall),('category_rates',category),('category_winners',winners),('completion_rates',completion),('reply_rates',reply)]:
    print('\n',name,'\n',table.to_string())
    table.to_csv(ROOT / (name+'.csv'),index=name!='category_winners')
print('Shortlisting gap (pp):',completion.loc['Complete','per_100']-completion.loc['Incomplete','per_100'])
print('Shortlisting rate ratio:',completion.loc['Complete','per_100']/completion.loc['Incomplete','per_100'])
print('No-reply gap (pp):',reply.loc['Unpaid','no_reply_pct']-reply.loc['Paid','no_reply_pct'])
print('Exploratory Fisher p:',fisher_exact(reply[['replied','no_reply']].to_numpy()).pvalue)
print('Exploratory Mann-Whitney p:',mannwhitneyu(df.loc[df.pay.eq('Paid'),'days_to_first_reply'].dropna(),df.loc[df.pay.eq('Unpaid'),'days_to_first_reply'].dropna()).pvalue)
# One chart: conversion by acquisition source, with sample sizes.
plot = overall.drop(index='Unknown').sort_values('per_100')
fig, ax = plt.subplots(figsize=(9,5))
bars=ax.barh([f'{s.title()} (n={int(n)})' for s,n in zip(plot.index,plot.applications)],plot.per_100)
ax.bar_label(bars,fmt='%.2f',padding=5)
ax.set_xlim(0,13); ax.set_xlabel('Hires per 100 applications'); ax.set_title('Referral leads hiring conversion',loc='left',weight='bold',pad=18)
ax.spines[['top','right','left']].set_visible(False); ax.grid(axis='x',alpha=.2); ax.set_axisbelow(True)
fig.text(.12,.02,'July–September 2026 | 1,185 known-source applications; 15 unknown excluded from chart.',fontsize=9)
fig.tight_layout(rect=[0,.06,1,1]); fig.savefig(ROOT/'insights.png',dpi=180); plt.close(fig)
