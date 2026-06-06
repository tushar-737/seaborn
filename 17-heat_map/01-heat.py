import matplotlib.pyplot as plt
import seaborn as sns
penguins=sns.load_dataset('penguins')
column=['bill_length_mm','bill_depth_mm','flipper_length_mm','body_mass_g']
sns.heatmap(data=penguins[column].corr(),annot=True,cmap='coolwarm',linewidths='02',linecolor='black')
plt.show()