# -----------------------------
# Imports
# -----------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import kagglehub
from kagglehub import KaggleDatasetAdapter

# Set the path to the file you'd like to load
file_path = "honeyproduction.csv"

# Load the latest version
df = kagglehub.load_dataset(
  KaggleDatasetAdapter.PANDAS,
  "jessicali9530/honey-production",
  file_path
)

# -----------------------------
# 1. Inspect the data
# -----------------------------
df.head()

# -----------------------------
# 2. Mean total production per year
# -----------------------------
prod_per_year = df.groupby('year')['totalprod'].mean().reset_index()

# -----------------------------
# 3. Create X (years) and reshape
# -----------------------------
X = prod_per_year['year']
X = X.values.reshape(-1, 1)

# -----------------------------
# 4. Create y (total production)
# -----------------------------
y = prod_per_year['totalprod']

# -----------------------------
# 5. Scatter plot: production vs year
# -----------------------------
plt.scatter(X, y)
plt.xlabel('Year')
plt.ylabel('Total Honey Production')
plt.title('Total Honey Production per Year')
plt.show()

# -----------------------------
# 6. Create linear regression model
# -----------------------------
regr = LinearRegression()

# -----------------------------
# 7. Fit the model
# -----------------------------
regr.fit(X, y)

# -----------------------------
# 8. Print slope and intercept
# -----------------------------
print("Slope:", regr.coef_)
print("Intercept:", regr.intercept_)

# -----------------------------
# 9. Predict on existing data
# -----------------------------
y_predict = regr.predict(X)

# -----------------------------
# 10. Plot regression line
# -----------------------------
plt.scatter(X, y)
plt.plot(X, y_predict)
plt.xlabel('Year')
plt.ylabel('Total Honey Production')
plt.title('Honey Production Trend')
plt.show()

# -----------------------------
# 11. Create future years (2013–2050)
# -----------------------------
X_future = np.array(range(2013, 2051))
X_future = X_future.reshape(-1, 1)

# -----------------------------
# 12. Predict future production
# -----------------------------
future_predict = regr.predict(X_future)

# -----------------------------
# 13. Plot future predictions
# -----------------------------
plt.plot(X_future, future_predict)
plt.xlabel('Year')
plt.ylabel('Predicted Honey Production')
plt.title('Predicted Honey Production to 2050')
plt.show()

# -----------------------------
# Bonus: Honey production in 2050
# -----------------------------
print("Predicted honey production in 2050:", future_predict[-1])
