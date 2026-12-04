import seaborn as sns
import matplotlib.pyplot as plt

flights = sns.load_dataset('flights')
print(flights)
print(flights.head())

sns.lineplot(x='year', y='passengers', data=flights)
plt.show()

print()
diamonds = sns.load_dataset("diamonds")
plt.figure(figsize=(12.8,7.2))

print(diamonds)
sns.scatterplot(x='carat', y='price', hue='cut', data=diamonds, alpha=.6)

plt.show()