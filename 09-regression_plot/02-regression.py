import matplotlib.pyplot as plt
import seaborn as sns
planets=sns.load_dataset('planets')
sns.regplot(data=planets,x='orbital_period',y='mass')
plt.show()