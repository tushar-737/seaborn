import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.pairplot(data=penguins,hue='sex',palette='pastel',diag_kind='hist')
plt.show()
#diagonal changed to hist
