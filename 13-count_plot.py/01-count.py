import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.countplot(data=penguins,x='species',hue='island',palette='Set2')
plt.show()