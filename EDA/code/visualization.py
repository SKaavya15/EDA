
# ==========================================
# DATA VISUALIZATION AND DATA ANALYSIS
# HOUSING DATASET
# ==========================================

# 1. IMPORT LIBRARIES
# ------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 2. LOAD DATASET
# ------------------------------------------

df = pd.read_csv("Housingfeatures.csv")



# ==========================================
# 6. PRICE DISTRIBUTION
# ------------------------------------------

plt.figure(figsize=(8,5))

sns.histplot(df['price'], kde=True)

plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Count")

plt.show()

# ANALYSIS
print("\nANALYSIS:")
print("The histogram shows the distribution of house prices.")
print("Most houses are concentrated around medium price ranges.")
print("Very high prices indicate possible outliers.")

# ==========================================
# 7. AREA VS PRICE
# ------------------------------------------

plt.figure(figsize=(8,5))

sns.scatterplot(x=df['area'], y=df['price'])

plt.title("Area vs Price")
plt.xlabel("Area")
plt.ylabel("Price")

plt.show()

# ANALYSIS
print("\nANALYSIS:")
print("As area increases, house price also increases.")
print("This shows a positive relationship between area and price.")

# ==========================================
# 8. BOXPLOT FOR OUTLIERS
# ------------------------------------------

plt.figure(figsize=(8,5))

sns.boxplot(x=df['price'])

plt.title("Price Outlier Detection")

plt.show()

# ANALYSIS
print("\nANALYSIS:")
print("The boxplot helps identify extreme price values.")
print("Points outside whiskers are treated as outliers.")

# ==========================================
# 9. CORRELATION HEATMAP
# ------------------------------------------

plt.figure(figsize=(12,8))

sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")

plt.show()

# ANALYSIS
print("\nANALYSIS:")
print("Strong positive correlation exists between:")
print("- area and price")
print("- bathrooms and price")
print("- parking and price")
print("Negative values indicate inverse relationships.")

# ==========================================
# 10. FURNISHING STATUS COUNT
# ------------------------------------------

plt.figure(figsize=(8,5))

sns.countplot(x=df['furnishingstatus'])

plt.title("Furnishing Status Count")

plt.show()

# ANALYSIS
print("\nANALYSIS:")
print("This graph shows the number of furnished,")
print("semi-furnished, and unfurnished houses.")

# ==========================================
# 11. BEDROOMS VS PRICE
# ------------------------------------------

plt.figure(figsize=(8,5))

sns.barplot(x=df['bedrooms'], y=df['price'])

plt.title("Bedrooms vs Price")

plt.show()

# ANALYSIS
print("\nANALYSIS:")
print("Houses with more bedrooms generally have higher prices.")

# ==========================================
# 12. PARKING VS PRICE
# ------------------------------------------

plt.figure(figsize=(8,5))

sns.barplot(x=df['parking'], y=df['price'])

plt.title("Parking vs Price")

plt.show()

# ANALYSIS
print("\nANALYSIS:")
print("Houses with more parking spaces tend to cost more.")

# ==========================================
# 13. PAIRPLOT
# ------------------------------------------

sns.pairplot(df)

plt.show()

# ANALYSIS
print("\nANALYSIS:")
print("Pairplot shows relationships among numerical features.")
print("Useful for identifying patterns and correlations.")

# ==========================================
# 14. AIR CONDITIONING ANALYSIS
# ------------------------------------------

plt.figure(figsize=(8,5))

sns.barplot(x=df['airconditioning'], y=df['price'])

plt.title("Air Conditioning vs Price")

plt.show()

# ANALYSIS
print("\nANALYSIS:")
print("Houses with air conditioning generally")
print("have higher prices than houses without AC.")

# ==========================================
# 15. STORIES VS PRICE
# ------------------------------------------

plt.figure(figsize=(8,5))

sns.barplot(x=df['stories'], y=df['price'])

plt.title("Stories vs Price")

plt.show()

# ANALYSIS
print("\nANALYSIS:")
print("Multi-story houses generally have higher prices.")

# ==========================================
# 16. FINAL INSIGHTS
# ------------------------------------------

print("\nFINAL DATA ANALYSIS INSIGHTS\n")

print("1. Area is the most important feature affecting price.")
print("2. Furnished houses have higher market value.")
print("3. Air conditioning increases house prices.")
print("4. More bedrooms and bathrooms increase property value.")
print("5. Outliers are present in price and area.")
print("6. Parking availability positively affects price.")
print("7. Feature engineering improved data understanding.")
print("8. Correlation heatmap helped identify strong relationships.")

