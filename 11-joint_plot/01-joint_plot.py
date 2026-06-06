import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.jointplot(data=penguins,x='body_mass_g',y='flipper_length_mm',hue='sex')
plt.show()