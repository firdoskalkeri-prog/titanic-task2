# Task 2: Exploratory Data Analysis (Titanic)

**Tools:** Pandas, Matplotlib, Seaborn, Plotly

## Inferences
- About 38% of passengers survived.
- Females survived more often (74%) than males (19%).
- Survival by class: 1st 63%, 2nd 47%, 3rd 24%.
- Fare is strongly right-skewed with high outliers.
- Age and Cabin have missing values.
- Pclass and Fare are negatively correlated (-0.55).

## Interview Questions
1. **Purpose of EDA:** To understand data quality, patterns and anomalies before modelling.
2. **Boxplots:** They show median, quartiles, spread and outliers.
3. **Correlation:** Strength and direction of a relationship (-1 to +1). It helps in feature selection but does not prove causation.
4. **Skewness:** Check histograms, compare mean with median, or use df.skew().
5. **Multicollinearity:** Predictors highly correlated with each other; check with a correlation matrix or VIF.
6. **Tools:** Pandas, Matplotlib, Seaborn, Plotly.
7. **EDA finding a problem:** In this project it showed missing Age and Cabin values and extreme fares.
8. **Visualization in ML:** It reveals outliers and patterns, guides preprocessing and explains results.
