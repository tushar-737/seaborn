import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
graph=sns.PairGrid(data=penguins,hue='sex',palette='Set2')
graph.map_diag(sns.histplot)
graph.map_lower(sns.scatterplot)
graph.map_upper(sns.kdeplot)
plt.show()