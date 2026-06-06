import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.kdeplot(data=penguins,x='body_mass_g',hue='species',fill=True,palette='pastel')
plt.show()