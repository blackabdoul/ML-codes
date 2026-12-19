"""
matplotlib_basics.py
Two figures built from the same student-scores data:
  Figure 1 - one line plot showing the anatomy of a plot
  Figure 2 - a 2x2 grid with the four core chart types
Run with:  python matplotlib_basics.py
"""

# ------------------------------------------------------------------
# 1. IMPORTS
# ------------------------------------------------------------------
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------------
# 2. DATA
# ------------------------------------------------------------------
rng = np.random.default_rng(42)
scores = rng.integers(40, 101, size=(5, 4))
names = ["Ama", "Kofi", "Awa", "Yao", "Fatou"]
df = pd.DataFrame(scores, index=names, columns=["Maths", "Physics", "Chem", "CS"])
tests = np.arange(1, 5)

print(df)

# ------------------------------------------------------------------
# 3. FIGURE 1 - anatomy of a single plot
# ------------------------------------------------------------------
fig1, ax = plt.subplots(figsize=(8, 5))
print(df.loc['Yao'])
ax.plot(tests, df.loc["Yao"], marker="o", label="Yao")
ax.plot(tests, df.loc["Awa"], marker="s", linestyle="--", label="Awa")

ax.set_title("Score per test")
ax.set_xlabel("Test number")
ax.set_ylabel("Score")
ax.set_xticks(tests)
ax.set_ylim(40, 100)
ax.legend() # JUST THE LABELS
ax.grid(alpha=0.3)

# fig1.tight_layout()
fig1.savefig("plots/1_anatomy.png", dpi=150)

# ------------------------------------------------------------------
# 4. FIGURE 2 - the four core chart types in a 2x2 grid
# ------------------------------------------------------------------
fig2, axs = plt.subplots(2, 2, figsize=(10, 7.5))

# 4a. top-left: LINE - one line per student
print(df.T)
axs[0, 0].plot(tests, df.T, marker="o")
axs[0, 0].legend(names, fontsize=8)
axs[0, 0].set_title("plot: trend over tests")
axs[0, 0].set_xticks(tests)

# 4b. top-right: BAR - average per student, with a pass line
avg = df.mean(axis=1)
axs[0, 1].bar(names, avg, color="teal")
axs[0, 1].axhline(70, color="red", linestyle="--")
axs[0, 1].set_title("bar: average per student")
axs[0, 1].set_ylim(0, 100)

# 4c. bottom-left: HISTOGRAM - distribution of 300 simulated scores
big = rng.normal(65, 12, 300) # 300 values with mean 65 and standard deviation of 12
print(big)
axs[1, 0].hist(big, bins=20, color="slateblue", edgecolor="white") # bins=number of equal ranges/bars/intervals for the 300 values you want in the normal distribution 
axs[1, 0].set_title("hist: 300 exam scores")

# 4d. bottom-right: SCATTER - Maths vs CS, each point labelled
axs[1, 1].scatter(df["Maths"], df["CS"], s=80, color="darkorange") # s = dot size
for n in names:
    axs[1, 1].annotate(n, (df.loc[n, "Maths"] + 1, df.loc[n, "CS"] + 1), fontsize=9) # to label each point with the student names
axs[1, 1].set_xlabel("Maths")
axs[1, 1].set_ylabel("CS")
axs[1, 1].set_title("scatter: Maths vs CS")

fig2.suptitle("fig, axs = plt.subplots(2, 2)  ->  axs[row, col]")
fig2.tight_layout()
fig2.savefig("plots/2_gallery.png", dpi=150)

print("Maths/CS correlation:", round(df["Maths"].corr(df["CS"]), 2))

# ------------------------------------------------------------------
# 5. SHOW
# ------------------------------------------------------------------
plt.show()