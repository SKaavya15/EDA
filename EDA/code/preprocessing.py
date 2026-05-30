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

df = pd.read_csv("Housingdata.csv")
print("checking missing values-----------------------------------")
print(df.isnull().sum())
print("Mean Imputation-------------------------------------------")
ar=df['area'] = df['area'].fillna(df['area'].mean())
print(ar)
print("median imputation-----------------------------------------")
bed=df['bedrooms'] = df['bedrooms'].fillna(df['bedrooms'].median())
print(bed)
print("mode imputation-------------------------------------------")
furnishing=df['furnishingstatus'] = df['furnishingstatus'].fillna(df['furnishingstatus'].mode()[0])
print(furnishing)
bathrooms=df['bathrooms'] = df['bathrooms'].fillna(df['bathrooms'].mode()[0])
print(bathrooms)
parking=df['parking'] = df['parking'].fillna(df['parking'].mode()[0])
print(ar)

# Save dataset after filling missing values

df.to_csv("HousingFilled.csv", index=False)

print("Dataset saved successfully")