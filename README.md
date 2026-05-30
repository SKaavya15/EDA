# Housing Price Prediction using Data Analysis and Machine Learning

## Project Overview

This project focuses on analyzing and predicting housing prices using Data Analysis, Data Preprocessing, Feature Engineering, and Machine Learning techniques in Python.

The project includes:

* Exploratory Data Analysis (EDA)
* Missing Value Handling
* Outlier Detection
* Data Cleaning & Wrangling
* Feature Engineering
* Feature Scaling
* Label Encoding
* Linear Regression Model Building
* Data Visualization

The main objective is to identify important factors affecting housing prices and build a predictive machine learning model.

---

# Dataset Information

The dataset contains various housing-related features such as:

| Feature          | Description                   |
| ---------------- | ----------------------------- |
| price            | House price                   |
| area             | Area of the house             |
| bedrooms         | Number of bedrooms            |
| bathrooms        | Number of bathrooms           |
| stories          | Number of floors              |
| parking          | Parking spaces                |
| mainroad         | Connected to main road        |
| guestroom        | Availability of guest room    |
| basement         | Basement availability         |
| airconditioning  | Air conditioning availability |
| furnishingstatus | Furnishing status             |

---

# Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn

---

# Project Workflow

## 1. Data Collection

* Imported housing dataset using Pandas.

## 2. Data Preprocessing

* Checked missing values
* Filled missing values using mean imputation
* Encoded categorical columns using Label Encoding
* Removed and analyzed outliers

## 3. Data Cleaning & Wrangling

* Feature scaling using StandardScaler
* Data transformation for better model performance

## 4. Exploratory Data Analysis (EDA)

Performed:

* Histogram plots
* Scatter plots
* Boxplots
* Correlation heatmaps
* Count plots
* Pairplots

## 5. Feature Engineering

Created new features:

* Total rooms
* Price per area

## 6. Model Building

Used:

* Linear Regression

## 7. Model Evaluation

Evaluated using:

* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* R² Score

---

# Key Insights

* Area has a strong positive relationship with house price.
* Houses with air conditioning generally cost more.
* Furnished houses have higher market value.
* Parking availability increases house prices.
* Outliers are present in the price distribution.

---

# Data Visualization

The project includes:

* Price Distribution Analysis
* Area vs Price Relationship
* Outlier Detection
* Air Conditioning Analysis
* Parking Analysis
* Furnishing Status Analysis

---

# Machine Learning Model

## Algorithm Used

* Linear Regression

## Model Performance Metrics

* MAE
* MSE
* RMSE
* R² Score

---

# Folder Structure

```bash
Housing-Price-Prediction/
│
├── dataset/
│   ├── Housing.csv
│   ├── Housing_Filled.csv
│   └── Housingfeatures.csv
│
├── notebooks/
│   └── EDA.ipynb
│
├── images/
│   └── Housing_Analysis.png
│
├── scripts/
│   ├── preprocessing.py
│   ├── featureengineering.py
│   ├── visualization.py
│   └── modelbuilding.py
│
└── README.md
```

---

# Installation

Install required libraries:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

---

# Run the Project

```bash
python preprocessing.py
python featureengineering.py
python visualization.py
python modelbuilding.py
```

---

# Future Improvements

* Use advanced regression models
* Hyperparameter tuning
* Deploy using Flask or Streamlit
* Improve feature engineering
* Add more datasets

---

# Conclusion

This project demonstrates the complete machine learning workflow from preprocessing to prediction. It helped in understanding:

* Data preprocessing
* Feature engineering
* Exploratory data analysis
* Visualization techniques
* Regression modeling

---

# Author

KAAVYA S

Data Analysis & Machine Learning Enthusiast
