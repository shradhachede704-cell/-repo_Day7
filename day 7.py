import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_csv("sales.csv")

print("Sales Data:")
print(df)


sales = np.array(df["Sales"])

print("\nSales Array:")
print(sales)


print("\nFirst Three Months Sales:")
print(sales[:3])

print("\nLast Three Months Sales:")
print(sales[3:])


print("\nMaximum Sales:", np.max(sales))
print("Minimum Sales:", np.min(sales))
print("Average Sales:", np.mean(sales))
print("Total Sales:", np.sum(sales))
print("Standard Deviation:", np.std(sales))


plt.figure(figsize=(7,5))
plt.bar(df["Month"], sales)
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("bar_chart.png")
plt.close()


plt.figure(figsize=(7,5))
plt.plot(df["Month"], sales, marker="o")
plt.title("Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.savefig("line_chart.png")
plt.close()


plt.figure(figsize=(6,6))
plt.pie(sales, labels=df["Month"], autopct="%1.1f%%", startangle=90)
plt.title("Sales Distribution")
plt.savefig("pie_chart.png")
plt.close()

print("\nGraphs have been saved successfully!")
print("Files created:")
print("1. bar_chart.png")
print("2. line_chart.png")
print("3. pie_chart.png")