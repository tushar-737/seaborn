import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.rugplot(data=penguins,y='body_mass_g',hue='species',palette='pastel',height=0.2)
plt.show()