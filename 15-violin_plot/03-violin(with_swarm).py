import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.violinplot(data=penguins,x='species',y='body_mass_g',palette='Set3')
sns.swarmplot(data=penguins,x='species',y='body_mass_g',color='black',size=3,palette='Set1',hue='island')
plt.show()