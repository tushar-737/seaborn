import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.set_style('ticks')
sns.set_context('notebook')
sns.scatterplot(data=penguins,x='species',y='body_mass_g',hue='island',style='sex',alpha=0.5)
plt.show()