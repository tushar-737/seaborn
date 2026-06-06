import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.set_style('whitegrid')
penguins=sns.scatterplot(x='flipper_length_mm',y='body_mass_g',hue='sex',data=penguins)
plt.show()