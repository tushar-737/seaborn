import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.boxplot(data=penguins,x='species',y='flipper_length_mm',hue='island')
plt.show()