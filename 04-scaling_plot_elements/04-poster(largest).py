import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.set_style('ticks')
sns.set_context('poster')
sns.scatterplot(x='flipper_length_mm',y='body_mass_g',hue='island',data=penguins)
plt.show()
