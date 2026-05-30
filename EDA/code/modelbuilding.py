import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
from scipy import stats
df = pd.read_csv("housingfeatures.csv")
X = df.drop('price', axis=1)

y = df['price']

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
model = LinearRegression()

model.fit(X_train, y_train)
y_pred = model.predict(X_test)
# MODEL EVALUTION
print("mae")
mae = mean_absolute_error(y_test, y_pred)

print(mae)
print("mse")
mse = mean_squared_error(y_test, y_pred)

print(mse)
print("r2")
r2 = r2_score(y_test, y_pred)

print(r2)