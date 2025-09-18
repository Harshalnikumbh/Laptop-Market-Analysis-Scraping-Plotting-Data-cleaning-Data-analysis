import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


df = pd.read_csv("5_cleaned_Dataset.csv")

# Calculate average price by RAM
avg_price_by_ram = df.groupby('RAM')['Price (USD $)'].mean().sort_values()

ram_palette = {
    '4GB': '#3D365C',
    '6GB': '#7C4585',
    '8GB': '#C95792',
    '12GB': '#D99D81',
    '16GB': '#118B50'
}

plt.figure(figsize=(10, 6))
sns.barplot(x=avg_price_by_ram.index, y=avg_price_by_ram.values, palette=ram_palette)

# Plot details
plt.title('Average Laptop Price by RAM Size', fontsize=14, fontweight='bold')
plt.xlabel('RAM Size')
plt.ylabel('Average Price (USD $)')

for index, value in enumerate(avg_price_by_ram.values):
    plt.text(index, value + 20, f"${int(value)}", ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.show()




