import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.set_context('notebook')
sns.set_style('whitegrid')
sns.lineplot(data=penguins,x='body_mass_g',y='flipper_length_mm',color='green',hue='island',style='sex')
plt.show()