# ============================================================
# PROJECT 3: Matplotlib Graph Showcase
# ============================================================

import matplotlib.pyplot as plt
import numpy as np

# ---------- Sample Data ----------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales  = [200, 250, 300, 280, 350, 400]
profit = [50, 70, 90, 80, 120, 150]

print("✅ Generating 5 different types of graphs...\n")

# ---------- 1. LINE PLOT ----------
plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker="o", color="blue", label="Sales")
plt.plot(months, profit, marker="s", color="green", label="Profit")
plt.title("Monthly Sales & Profit (Line Plot)")
plt.xlabel("Month")
plt.ylabel("Amount (in \$1000)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("1_line_plot.png")
plt.show()
print("📊 1. Line Plot created → 1_line_plot.png")

# ---------- 2. BAR CHART ----------
plt.figure(figsize=(8, 5))
plt.bar(months, sales, color="skyblue", edgecolor="black")
plt.title("Sales per Month (Bar Chart)")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("2_bar_chart.png")
plt.show()
print("📊 2. Bar Chart created → 2_bar_chart.png")

# ---------- 3. PIE CHART ----------
plt.figure(figsize=(7, 7))
plt.pie(sales, labels=months, autopct="%1.1f%%", startangle=90,
        colors=["#FF9999", "#66B3FF", "#99FF99", "#FFCC99", "#C2C2F0", "#FFB3E6"])
plt.title("Sales Distribution by Month (Pie Chart)")
plt.tight_layout()
plt.savefig("3_pie_chart.png")
plt.show()
print("📊 3. Pie Chart created → 3_pie_chart.png")

# ---------- 4. SCATTER PLOT ----------
np.random.seed(42)
x = np.random.rand(50) * 100
y = x * 0.5 + np.random.randn(50) * 10

plt.figure(figsize=(8, 5))
plt.scatter(x, y, color="red", alpha=0.6, edgecolor="black")
plt.title("Random Data (Scatter Plot)")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.grid(True)
plt.tight_layout()
plt.savefig("4_scatter_plot.png")
plt.show()
print("📊 4. Scatter Plot created → 4_scatter_plot.png")

# ---------- 5. HISTOGRAM ----------
data = np.random.normal(loc=70, scale=10, size=200)

plt.figure(figsize=(8, 5))
plt.hist(data, bins=15, color="purple", edgecolor="black")
plt.title("Test Scores Distribution (Histogram)")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("5_histogram.png")
plt.show()
print("📊 5. Histogram created → 5_histogram.png")

print("\n🎉 All 5 graphs created and saved successfully!")