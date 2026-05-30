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
df = pd.read_csv("housingwc.csv")
df['total_rooms'] = (
    df['bedrooms'] + df['bathrooms']
)
print(df.head())
df['price_per_area'] = (
    df['price'] / (df['area'] + 1)
)
print(df.head())
df.to_csv("Housingfeatures.csv", index=False)

print("Dataset saved successfully")