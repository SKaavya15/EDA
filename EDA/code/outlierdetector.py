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
df = pd.read_csv("HousingFilled.csv")
z = np.abs(stats.zscore(df[['price', 'area']]))

print(z)
remove= df[(z < 3).all(axis=1)]
print(remove)
df.to_csv("housing.csv",index=False)

print("Dataset saved successfully")