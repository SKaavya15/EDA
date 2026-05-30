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
df = pd.read_csv("housingencoded.csv")
print(df.duplicated().sum())

df = df.drop_duplicates()
scaler = StandardScaler()

numerical_columns = [
    'area',
    'bedrooms',
    'bathrooms',
    'stories',
    'parking'
]

df[numerical_columns] = scaler.fit_transform(
    df[numerical_columns]
)
df.to_csv("housingwc.csv",index=False)

print("Dataset saved successfully")
