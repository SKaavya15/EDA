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
print(df.head())
print("info of the dataset---------------------------------------")
print(df.info())
print("statistical summary---------------------------------------")
print(df.describe())
print("checking missing values-----------------------------------")
print(df.isnull().sum())
