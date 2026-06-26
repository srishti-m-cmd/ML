# Develop a program to create histograms for all numerical features and analyze the distribution of each feature. Generate box plots for all numerical features and identify any outliers. Use California Housing dataset.


import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing

housing_df = fetch_california_housing(as_frame=True).frame

num_cols=housing_df.select_dtypes(np.number).columns

plt.figure(figsize=(15, 10))
for i, col in enumerate(num_cols,1):
    plt.subplot(3, 3, i )
    sns.histplot(housing_df[col], kde=True, bins=30)
    plt.title(col)
plt.tight_layout()
plt.show()

plt.figure(figsize=(15, 10))
for i, col in enumerate(num_cols,1):
    plt.subplot(3, 3, i )
    sns.boxplot(x=housing_df[col])
    plt.title(col)
plt.tight_layout()
plt.show()

print("Outliers Detection:")
for col in num_cols:
   Q1,Q3=housing_df[col].quantile([0.25,0.75])
   IQR=Q3-Q1
   outliers=housing_df[(housing_df[col]<Q1-1.5*IQR) | (housing_df[col]>Q3+1.5*IQR)]
   print(f"{col}: {len(outliers)} outliers")
print("\nDataset Summary:")
print(housing_df.describe())
