import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# constructing a scattergram
sp_x = [2,3,4,5,2,8,6,9,12,1,7,1]
sp_y = [10,3,4,12,5,12,4,5,6,8,9,10]
plt.scatter(sp_x,sp_y)
plt.show()

# constructing a barchart (categorical value)
b_x = ['0-3', '4-6', '7-9']
b_y = [20,50,30]
plt.bar(b_x,b_y)
plt.show()

# constructing a histogram
h_x = [7,7,7,1,1,0,0,4,5,5,6,6,8,9,9,10]
plt.hist(h_x, bins = 2)
plt.show()

# 9/10/2026 (missed class)

# Generate sample data(1000 data points from a normal distribution)
np.random.seed(42) #for reproducibility
data=np.random.normal(loc=50, scale=10, size=1000) #loc is mean scale is variances/sd size is number of data points

#create the histogram plot
plt.figure(figsize=(8,6))
plt.hist(
            data,
            bins=25, #Number of intervals/bars/ranges
            color='skyblue', #Bar color
            edgecolor='black', #Border around the bars to make them scannable
            alpha=0.7, #Transparency of the bars 
        )
plt.title('Frequency Distribution of Sample Data', fontsize=14, fontweight='bold')
plt.xlabel('Values', fontsize=12)
plt.ylabel('Frequency (counts)', fontsize=12)
#Add a light grid to visual alignment of the bars
plt.grid(axis='y', alpha=.3)
#Display
plt.show()

# 16/10/2026
fig,my_ax = plt.subplots()
a = [1,2,3,4]
b = [7,3,1,4]

my_ax.scatter(a,b)

plt.show()

# plotting from panda dataframe
fig,my_ax2 = plt.subplots(figsize=(12.8,7.2))

df= pd.DataFrame({'A': [1,2,3,4], 'B': [7,3,1,4]})

df.plot(kind='scatter', x='A', y='B', ax = my_ax2)

plt.show()

# two different plots
fig, axs = plt.subplots(1,2, figsize=(12.8,7.2)) # 1 row 2 columns

df= pd.DataFrame({'A': [1,2,3,4], 'B': [7,3,1,4]})

axs[0].scatter(df['A'], df['B'])

axs[1].plot(df['A'], df['B'])

axs[0].set_title('Chart 1')
axs[0].set_xlabel('Age')
axs[0].set_ylabel('Number of Tries')
axs[0].set_xticks([1,2,3,4])
axs[0].set_yticks([1,2,3,4])

plt.show()

#
fig, axs = plt.subplots(2,3, figsize=(12.8,7.2)) # 1 row 2 columns
fig.set_facecolor('red')
plt.show()