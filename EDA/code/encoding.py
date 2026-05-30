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
df = pd.read_csv("housing.csv")
le = LabelEncoder()

categorical_columns = [
    'mainroad',
    'guestroom',
    'basement',
    'airconditioning',
    'prefarea',
    'furnishingstatus',
    'hotwaterheating'
]

for col in categorical_columns:
    df[col] = le.fit_transform(df[col])
print(df.head())
df['hotwaterheating'] = le.fit_transform(
    df['hotwaterheating']
)
le.fit_transform(df['hotwaterheating'])
print(df['hotwaterheating'].unique())

df.to_csv("housingencoded.csv",index=False)

print("Dataset saved successfully")
