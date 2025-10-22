import pandas as pd
import statsmodels.api as sm
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_excel("cat_memes_2017_2024_full.xlsx")

df['COVID'] = df['Year'].isin([2020, 2021]).astype(int)

df = df.dropna(subset=["Upvotes", "Year"])
df["Upvotes"] = pd.to_numeric(df["Upvotes"], errors="coerce")
df = df.dropna(subset=["Upvotes"])

year_dummies = pd.get_dummies(df['Year'], prefix='Year')

year_dummies = year_dummies.drop(columns=['Year_2020', 'Year_2021'], errors='ignore')

if 'Year_2017' in year_dummies.columns:
    year_dummies = year_dummies.drop(columns=['Year_2017'])

X = pd.concat([year_dummies, df[['COVID']]], axis=1)
X = sm.add_constant(X).astype(float)
y = df['Upvotes'].astype(float)

model = sm.OLS(y, X).fit()
print(model.summary())

plt.figure(figsize=(8, 5))
sns.boxplot(x='COVID', y='Upvotes', data=df, palette=["#FF9999", "#99CCFF"])
plt.xticks([0, 1], ['Non-COVID (ostatní)', 'COVID roky (2020–2021)'])
plt.title('Rozdělení počtu upvotů podle období COVID-19')
plt.ylabel('Počet upvotů')
plt.xlabel('Období')
plt.tight_layout()
plt.show()
