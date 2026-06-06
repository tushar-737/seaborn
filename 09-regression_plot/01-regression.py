import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.regplot(data=penguins,x='body_mass_g',y='flipper_length_mm',color='green')
plt.show()