import seaborn as sns
import pandas as pd
import numpy as np
print(sns.get_dataset_names())
df=sns.load_dataset('penguins')
print(df.head())
print(df['species'].value_counts())
print(df['island'].value_counts())