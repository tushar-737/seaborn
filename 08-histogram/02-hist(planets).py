import matplotlib.pyplot as plt
import seaborn as sns
planets=sns.load_dataset('planets')
sns.histplot(data=planets.head(10),x='orbital_period')
plt.show()