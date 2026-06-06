import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
sns.pairplot(data=penguins,hue='sex',palette='pastel')
plt.show()
#diagonal=kde plot
#lower and upper triangle=scatter plot