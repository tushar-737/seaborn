import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.set_style('ticks')
sns.set_context('notebook')
sns.striplot(data=penguins,x='species',y='body_mass_g',hue='island',dodge=True)
plt.show()