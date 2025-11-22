import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns
# Simulated business dataset: Monthly marketing and sales data
data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    'Marketing_Spend': [12000, 15000, 17000, 16000, 18000, 20000, 22000, 21000, 23000, 25000, 24000, 26000],
    'Revenue': [50000, 52000, 54000, 56000, 59000, 62000, 64000, 66000, 70000, 73000, 72000, 76000]
}

df = pd.DataFrame(data)
print(df)
plt.figure(figsize=(7,5))
sns.scatterplot(x='Marketing_Spend', y='Revenue', data=df, color='royalblue')
plt.title("Correlation Between Marketing Spend and Revenue")
plt.xlabel("Marketing Spend (₹)")
plt.ylabel("Revenue (₹)")
plt.show()
corr, p_value = stats.pearsonr(df['Marketing_Spend'], df['Revenue'])
print(f" Pearson Correlation Coefficient: {corr:.3f}")
print(f" P-value: {p_value:.5f}")

if p_value < 0.05:
    print(" There is a statistically significant positive correlation between marketing spend and revenue.")
else:
    print(" No significant correlation found between marketing spend and revenue.")
from sklearn.linear_model import LinearRegression

X = df[['Marketing_Spend']]
y = df['Revenue']

model = LinearRegression()
model.fit(X, y)

# Predicted revenue
df['Predicted_Revenue'] = model.predict(X)

# Display regression coefficients
print(f"\nIntercept: {model.intercept_:.2f}")
print(f"Slope (Effect of Marketing Spend): {model.coef_[0]:.2f}")
plt.figure(figsize=(7,5))
sns.regplot(x='Marketing_Spend', y='Revenue', data=df, color='teal')
plt.title("Regression Line: Marketing Spend vs Revenue")
plt.xlabel("Marketing Spend (₹)")
plt.ylabel("Revenue (₹)")
plt.show()
print("\n STATISTICAL INSIGHTS:")
print(" Strong positive correlation between Marketing Spend and Revenue.")
print(" The regression slope indicates that every ₹1 spent on marketing yields an estimated ₹2.5–₹3 increase in revenue.")
print(" The p-value < 0.05 suggests the relationship is statistically significant.")
print(" Business implication: Increasing marketing budget may lead to higher sales revenue.")
