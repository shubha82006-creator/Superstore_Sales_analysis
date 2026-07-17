import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Netflix-style dark theme
plt.style.use("dark_background")
NETFLIX_RED = "#7986C5B7"

# Create images folder
os.makedirs("images", exist_ok=True)

# Load dataset
df = pd.read_csv("Dataset/Sample - Superstore.csv", encoding="latin1")

# Display basic information
print("=" * 60)
print("SUPERSTORE SALES ANALYSIS")
print("=" * 60)

print("\nFirst 5 Rows")
print(df.head())

print("\nShape:", df.shape)

print("\nColumns")
print(df.columns)

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

# -----------------------------
# Data Preprocessing
# -----------------------------
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

df["Month"] = df["Order Date"].dt.month_name()
df["Year"] = df["Order Date"].dt.year

# -----------------------------
# Total Sales and Profit
# -----------------------------
print("\nTotal Sales : ", round(df["Sales"].sum(), 2))
print("Total Profit: ", round(df["Profit"].sum(), 2))

plt.figure(figsize=(8,6))

df.groupby("Category")["Sales"].sum().sort_values().plot(
    kind="bar",
    color="#55D1A1"
)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("images/sales_by_category.png", dpi=300)
plt.show()

plt.figure(figsize=(8,6))

df.groupby("Category")["Profit"].sum().sort_values().plot(
    kind="bar",
    color="#D971E0"
)

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")

plt.tight_layout()
plt.savefig("images/profit_by_category.png", dpi=300)
plt.show()

plt.figure(figsize=(7,7))

df.groupby("Region")["Sales"].sum().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")
plt.title("Sales by Region")

plt.savefig("images/sales_region.png", dpi=300)
plt.show()

plt.figure(figsize=(12,6))

df.groupby("State")["Sales"].sum().sort_values(ascending=False).head(10).plot(
    kind="bar",
    color="#E56C09"
)

plt.title("Top 10 States by Sales")

plt.tight_layout()

plt.savefig("images/top_states.png", dpi=300)
plt.show()

plt.figure(figsize=(12,6))

df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(10).plot(
    kind="bar",
    color="#09CFE5"
)

plt.title("Top 10 Customers")

plt.tight_layout()

plt.savefig("images/top_customers.png", dpi=300)
plt.show()

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(12,6))

monthly_sales.plot(
    marker="o",
    color="steelblue"
)

plt.title("Monthly Sales Trend")

plt.ylabel("Sales")

plt.grid(True)

plt.tight_layout()

plt.savefig("images/monthly_sales.png", dpi=300)
plt.show()

plt.figure(figsize=(10,6))

plt.hist(
    df["Sales"],
    bins=30,
    color="#09E5A3",
    edgecolor="white"
)

plt.title("Sales Distribution")

plt.xlabel("Sales")

plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("images/sales_histogram.png", dpi=300)
plt.show()

plt.figure(figsize=(8,6))

sns.boxplot(y=df["Profit"], color="#E50914")

plt.title("Profit Distribution")

plt.tight_layout()

plt.savefig("images/profit_boxplot.png", dpi=300)
plt.show()

plt.figure(figsize=(8,6))

sns.heatmap(
    df[["Sales","Quantity","Discount","Profit"]].corr(),
    annot=True,
    cmap="Reds"
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig("images/correlation_heatmap.png", dpi=300)
plt.show()

print("\n" + "="*60)
print("BUSINESS INSIGHTS")
print("="*60)

print(f"\nTotal Sales : ${df['Sales'].sum():,.2f}")
print(f"Total Profit: ${df['Profit'].sum():,.2f}")

print("\nBest Selling Category:")
print(df.groupby("Category")["Sales"].sum().idxmax())

print("\nMost Profitable Category:")
print(df.groupby("Category")["Profit"].sum().idxmax())

print("\nRegion with Highest Sales:")
print(df.groupby("Region")["Sales"].sum().idxmax())

print("\nTop State by Sales:")
print(df.groupby("State")["Sales"].sum().idxmax())

print("\nTop Customer:")
print(df.groupby("Customer Name")["Sales"].sum().idxmax())

print("\nMost Sold Sub-Category:")
print(df.groupby("Sub-Category")["Quantity"].sum().idxmax())
