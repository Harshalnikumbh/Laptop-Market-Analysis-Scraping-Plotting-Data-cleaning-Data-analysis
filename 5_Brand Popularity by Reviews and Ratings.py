import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load data
df = pd.read_csv("5_cleaned_Dataset.csv")

# Extract brand from 'Laptop Title'
df['Brand'] = df['Laptop Title'].str.split().str[0]

#Group by brand
brand_stats = df.groupby('Brand').agg({
    'Total Reviews': 'sum',
    'Rating': 'mean'
}).reset_index()

#Get top 10 brands by Total Reviews
top_brands = brand_stats.sort_values('Total Reviews', ascending=False).head(10)

#Plot double bar chart
x = np.arange(len(top_brands))
width = 0.35

fig, ax = plt.subplots(figsize=(12, 6))

bars1 = ax.bar(x - width/2, top_brands['Total Reviews'], width, label='Total Reviews', color='#799EFF')
bars2 = ax.bar(x + width/2, top_brands['Rating'], width, label='Average Rating', color='#B12C00')

#Axis settings
ax.set_ylabel('Count / Rating')
ax.set_title('Top 10 Laptop Brands by Total Reviews and Average Rating')
ax.set_xticks(x)
ax.set_xticklabels(top_brands['Brand'], rotation=45, ha='right')
ax.legend()

#Annotations
for bar in bars1:
    height = bar.get_height()
    ax.annotate(f'{int(height)}', xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=8)

for bar in bars2:
    height = bar.get_height()
    ax.annotate(f'{round(height,1)}', xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=8)

plt.tight_layout()
plt.show()
