import matplotlib.pyplot as plt

import numpy as np
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.barplot(data=penguins,x='species',y='flipper_length_mm',hue='sex',estimator=np.sum)
plt.show()