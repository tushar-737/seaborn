import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.violinplot(data=penguins,x='species',y='flipper_length_mm',hue='sex',split=True,inner='box')
plt.show()