import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.set_context('notebook')
sns.histplot(data=penguins,x='body_mass_g',hue='sex')
plt.show()