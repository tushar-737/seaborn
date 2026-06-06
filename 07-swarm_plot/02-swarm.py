import matplotlib.pyplot as plt
import seaborn as sns
planets=sns.load_dataset('planets')
print(planets.head())
sns.swarmplot(y='orbital_period',x='mass',hue='distance',data=planets)
plt.show()