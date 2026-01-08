import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load real dataset
df = sns.load_dataset("tips")

print(df.head())

# ==============================
# 1. Line Chart – Average Tip by Day
# ==============================

avg_tip = df.groupby("day", observed=True)["tip"].mean()

plt.figure()
plt.plot(avg_tip.index, avg_tip.values)
plt.title("Average Tip by Day")
plt.xlabel("Day")
plt.ylabel("Average Tip")
plt.show()

# ==============================
# 2. Bar Chart – Total Bill by Gender
# ==============================

plt.figure()
sns.barplot(x="sex", y="total_bill", data=df)
plt.title("Total Bill by Gender")
plt.show()

# ==============================
# 3. Histogram – Total Bill Distribution
# ==============================

plt.figure()
plt.hist(df["total_bill"])
plt.title("Distribution of Total Bill")
plt.xlabel("Total Bill")
plt.ylabel("Frequency")
plt.show()

# ==============================
# 4. Scatter Plot – Total Bill vs Tip
# ==============================

plt.figure()
plt.scatter(df["total_bill"], df["tip"])
plt.title("Total Bill vs Tip")
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.show()

# ==============================
# 5. Box Plot – Tips by Day
# ==============================

plt.figure()
sns.boxplot(x="day", y="tip", data=df)
plt.title("Tip Distribution by Day")
plt.show()

# ==============================
# 6. Heatmap – Correlation
# ==============================

plt.figure()
corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True)
plt.title("Correlation Heatmap")
plt.show()
