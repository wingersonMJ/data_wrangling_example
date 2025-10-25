
import pandas as pd
import numpy as np 
import pingouin as pg

from scipy.stats import ttest_rel
from scipy.stats import ttest_ind
from scipy.stats import pearsonr

import statsmodels.api as sm

import seaborn as sns
import matplotlib.pyplot as plt

pd.set_option('display.max_rows', None)     
pd.set_option('display.max_columns', None)   
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)

print('done')

file_path = '..\\Wingerson_WranglingMidterm.xlsx'
df = pd.read_excel(file_path)

df.shape
df.isna().sum()

# complete cases for target vars (anx_t and dep_t)
df.dropna(axis=0, subset='anx_t', inplace=True)
df.dropna(axis=0, subset='dep_t', inplace=True)

# fill NaN with mean or mode
df.isna().sum()
df['inj_finalfu'].fillna(df['inj_finalfu'].mean().round(0), inplace=True)
df['conc_hx_yn'].fillna(df['conc_hx_yn'].mean().round(0), inplace=True)
df['fatigue_t'].fillna(df['fatigue_t'].mean().round(1), inplace=True)
df['peer_t'].fillna(df['peer_t'].mean().round(1), inplace=True)

# check for dupes 
df.duplicated(subset=None, keep='first')

# split inj month/year into month and year columns
df['inJ_month_year'] = pd.to_datetime(df['inJ_month_year'])
df['month'] = df['inJ_month_year'].dt.month
df['year'] = df['inJ_month_year'].dt.year


################ Exploring the data

# Aim 1: Does anx change throughout recovery
t_stat, p_value = ttest_rel(df['anx_t'], df['anx_t2'])
mean_diff = (df['anx_t2'] - df['anx_t']).mean()
hedges_g = pg.compute_effsize(df['anx_t'], df['anx_t2'], paired=True, eftype='hedges')
print(f"t-stat: {t_stat} |", f"mean diff: {mean_diff} |", f"hedges g: {hedges_g}")
print(f"p-value: {p_value}")

sns.kdeplot(df['anx_t'], fill=True, color="grey", label="Visit 1")
sns.kdeplot(df['anx_t2'], fill=True, color="slateblue", label="Visit 2")
plt.xlabel("Self-reported anxiety t-score")
plt.legend()
plt.savefig('figs\\kd_plots_anxiety.png')
plt.show()

t_stat, p_value = ttest_rel(df['dep_t'], df['dep_t2'])
mean_diff = (df['dep_t2'] - df['dep_t']).mean()
hedges_g = pg.compute_effsize(df['dep_t'], df['dep_t2'], paired=True, eftype='hedges')
print(f"t-stat: {t_stat} |", f"mean diff: {mean_diff} |", f"hedges g: {hedges_g}")
print(f"p-value: {p_value}")

sns.kdeplot(df['dep_t'], fill=True, color="grey", label="Visit 1")
sns.kdeplot(df['dep_t2'], fill=True, color="slateblue", label="Visit 2")
plt.xlabel("Self-reported depression t-score")
plt.legend()
plt.savefig('figs\\kd_plots_depression.png')
plt.show()


# Aim 2: Are age, sex, or concussion history associated with anx_t
correlation_coefficient, p_value = pearsonr(df['anx_t'], df['age_visit'])
print(correlation_coefficient, p_value)

group1 = df[df['sex'] == 0]['anx_t']
group2 = df[df['sex'] == 2]['anx_t']
t_stat, p_value = ttest_ind(group1, group2)
mean_diff = group1.mean() - group2.mean()
print(t_stat, p_value)
print(mean_diff)

group1 = df[df['conc_hx_yn'] == 0]['anx_t']
group2 = df[df['conc_hx_yn'] == 1]['anx_t']
t_stat, p_value = ttest_ind(group1, group2)
mean_diff = group1.mean() - group2.mean()
print(t_stat, p_value)
print(mean_diff)

formula = "anx_t ~ C(conc_hx_yn) + C(sex) + age_visit"
model = sm.OLS.from_formula(formula, data=df).fit()
print(model.summary())

formula = "dep_t ~ C(conc_hx_yn) + C(sex) + age_visit"
model = sm.OLS.from_formula(formula, data=df).fit()
print(model.summary())


# Aim 3: Is peer relationships associated with anx_t2?
correlation_coefficient, p_value = pearsonr(df['anx_t2'], df['peer_t'])
print(correlation_coefficient, p_value)

formula = "anx_t2 ~ anx_t + peer_t"
model = sm.OLS.from_formula(formula, data=df).fit()
print(model.summary())

formula = "dep_t2 ~ dep_t + peer_t"
model = sm.OLS.from_formula(formula, data=df).fit()
print(model.summary())