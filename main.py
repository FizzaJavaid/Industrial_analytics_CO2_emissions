import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

# Data set creation
emissions_data = {
    'Energy_Consumption':[200,250,300,150,400,220,280,330,180,360],
    'Temperature':[350,355,360,345,370,352,358,365,348,375],
    'Production_output':[500,520,600,450,700,510,580,630,470,680],
    'CO2_Emissions':[300,340,390,250,500,320,370,420,270,480]
}
df = pd.DataFrame(emissions_data)

# Features and target selection
X = df[['Energy_Consumption', 'Temperature', 'Production_output']]
y = df['CO2_Emissions']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Models
lr = LinearRegression()
rf = RandomForestRegressor(n_estimators=100, random_state=42)

# Train
lr.fit(X_train, y_train)
rf.fit(X_train, y_train)

# Predict
lr_pred = lr.predict(X_test)
rf_pred = rf.predict(X_test)

# Evaluate
print("Linear Regression MSE:", mean_squared_error(y_test, lr_pred))
print("Random Forest MSE:", mean_squared_error(y_test, rf_pred))

# Visualize
sns.pairplot(df)
plt.show()

if mean_squared_error(y_test, lr_pred) < mean_squared_error(y_test, rf_pred):
    print("Linear Regression performs better")
else:
    print("Random Forest performs better")



