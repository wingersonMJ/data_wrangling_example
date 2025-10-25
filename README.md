# Simple data wrangling with real-world data

This project was motivated by an interest in exploring basic data wrangling, statistical modeling, and visualization techniques using real clinical 
data. The goal was not to build a predictive model, but rather to practice cleaning and organizing data, running simple linear regressions, and creating 
clear figures to summarize relationships between demographic and psychosocial variables.  

Link to presentation: https://figshare.com/articles/presentation/Exploring_Data_Wrangling_/30443549  

### Predicting post-concussion anxiety:

**Kernel density plots of self-reported anxiety:**  
Density curves show the distribution of self-reported anxiety t-scores at Visit 1 (gray) and Visit 2 (purple).

<img src="figs\kd_plots_anxiety.png" width = 600>
<br>
<br>

**Initial post-injury anxiety and demographic covariates:**  
Linear regression predicting self-reported anxiety within two weeks of concussion. Predictors include sex, prior concussion history, and age at visit. Sex 
was a significant predictor (p = 0.024), with females showing higher anxiety scores. Age and concussion history were not significant predictors.

<img src="figs\anx_demographics.png" width = 600>
<br>
<br>

**Anxiety after symptom resolution and psychosocial predictors:**  
Linear regression predicting self-reported anxiety after symptoms have resolved (months later). Predictors include initial post-injury anxiety scores and 
initial post-injury peer relationship scores. Initial post-injury anxiety scores were strongly associated with anxiety scores after symptom resolution 
(p < 0.001), while peer relationships was not significant.

<img src="figs\anx_time2.png" width = 600>
<br>
<br>

### Predicting post-concussion depression: 

**Kernel density plots of self-reported depression:**  
Density curves show the distribution of self-reported depression t-scores at Visit 1 (gray) and Visit 2 (purple).

<img src="figs\kd_plots_depression.png" width = 600>
<br>
<br>

**Initial post-injury depression and demographic covariates:**  
Linear regression predicting self-reported depression within two weeks of concussion. Predictors include sex, prior concussion history, and age at visit. 
Sex was again a significant predictor (p = 0.003), with higher depression scores among females. No associations were observed for age or concussion 
history.

<img src="figs\dep_demographics.png" width = 600>
<br>
<br>

**Depression after symptom resolution and psychosocial predictors:**  
Linear regression predicting self-reported depression after symptoms have resolved (months later). Predictors include initial post-injury depression 
scores and initial post-injury peer relationship scores. Initial post-injury depression scores were strongly associated with depression scores after 
symptom resolution (p 0.001), while peer relationships was not significant.

<img src="figs\dep_time2.png" width = 600>