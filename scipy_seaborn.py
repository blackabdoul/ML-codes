import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats, optimize

# ---------------- DATA: 60 students ----------------
rng = np.random.default_rng(0)
n = 60
hours = rng.uniform(1, 10, n).round(1)                       # weekly study hours
cls = rng.choice(["A", "B"], n)                               # class
maths = (40 + 4 * hours + rng.normal(0, 8, n)).clip(0, 100).round()
cs = (45 + 3 * hours + np.where(cls == "B", 6, 0) + rng.normal(0, 9, n)).clip(0, 100).round()
df = pd.DataFrame({"hours": hours, "class": cls, "maths": maths, "cs": cs})
print(df.head(), "\n")

# ---------------- SCIPY ----------------
print("1. describe:", stats.describe(df["maths"]), "\n")

# normal distribution: mean 65, std 12
dist = stats.norm(loc=65, scale=12)
print("2. P(score < 50)      =", round(dist.cdf(50), 3))
print("   P(score > 85)      =", round(1 - dist.cdf(85), 3))
print("   top-10% cutoff     =", round(dist.ppf(0.90), 1), "\n")

# correlation test: small vs large sample
r5, p5 = stats.pearsonr([87, 92, 45, 86, 47], [79, 45, 72, 83, 91])
r, p = stats.pearsonr(df["hours"], df["maths"])
print(f"3. Physics~Chem (n=5):  r={r5:.2f}, p={p5:.3f}")
print(f"   hours~maths (n=60):  r={r:.2f}, p={p:.2e}\n")

# t-test: is class B better at CS?
a = df.loc[df["class"] == "A", "cs"]
b = df.loc[df["class"] == "B", "cs"]
t, p = stats.ttest_ind(a, b)
print(f"4. CS mean A={a.mean():.1f}  B={b.mean():.1f}   t={t:.2f}, p={p:.3f}\n")

# linear regression: predict maths from hours
res = stats.linregress(df["hours"], df["maths"])
print(f"5. maths = {res.intercept:.1f} + {res.slope:.2f} * hours   (R^2={res.rvalue**2:.2f})")
print("   prediction for 7h:", round(res.intercept + res.slope * 7, 1), "\n")

# same line found by MINIMIZING the error (this is what ML training is)
def mse(params):
    b0, b1 = params
    pred = b0 + b1 * df["hours"]
    return ((df["maths"] - pred) ** 2).mean()

opt = optimize.minimize(mse, x0=[0, 0])
print("6. minimize found  b0=%.1f  b1=%.2f   (final MSE=%.1f)" % (*opt.x, opt.fun))

# ---------------- SEABORN ----------------
sns.set_theme(style="whitegrid")
fig, axs = plt.subplots(2, 2, figsize=(11, 8))

sns.histplot(data=df, x="maths", kde=True, ax=axs[0, 0])
axs[0, 0].set_title("histplot + kde: distribution")

sns.boxplot(data=df, x="class", y="cs", ax=axs[0, 1])
axs[0, 1].set_title("boxplot: CS by class")

sns.regplot(data=df, x="hours", y="maths", ax=axs[1, 0])
axs[1, 0].set_title("regplot: hours -> maths + fitted line")

sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", vmin=-1, vmax=1, ax=axs[1, 1])
axs[1, 1].set_title("heatmap: correlation matrix")

fig.tight_layout()
fig.savefig("3_seaborn.png", dpi=110)

g = sns.pairplot(df, hue="class", height=2.3)
g.savefig("4_pairplot.png", dpi=100)
plt.show()