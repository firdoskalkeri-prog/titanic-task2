import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

df = pd.read_csv("Titanic-Dataset.csv")

# 1. Summary statistics
df.info()
print(df.describe())
print(df.describe(include="object"))
print("Median:\n", df.median(numeric_only=True))
print("Missing:\n", df.isnull().sum())
print("Skewness:\n", df.skew(numeric_only=True))

num = ["Age", "Fare", "SibSp", "Parch"]

def save(name):
    plt.tight_layout()
    plt.savefig(name)
    plt.show()
    plt.close()

# 2. Histograms and boxplots
df[num].hist(bins=30, figsize=(10, 7))
save("histograms.png")

fig, axes = plt.subplots(1, 4, figsize=(14, 4))
for ax, col in zip(axes, num):
    sns.boxplot(y=df[col], ax=ax)
    ax.set_title(col)
save("boxplots.png")

# 3. Relationships
cols = ["Survived", "Pclass"] + num
sns.heatmap(df[cols].corr(), annot=True, cmap="coolwarm", fmt=".2f")
save("correlation.png")

sns.pairplot(df[["Survived", "Age", "Fare", "Pclass"]].dropna(), hue="Survived")
save("pairplot.png")

# 4. Patte
