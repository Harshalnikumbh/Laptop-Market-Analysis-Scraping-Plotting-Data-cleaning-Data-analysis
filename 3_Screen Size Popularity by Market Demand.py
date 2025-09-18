import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv("5_cleaned_Dataset.csv")

bins = [0, 500, 1000, df['Price (USD $)'].max()]
labels = ['Budget (<$500)', 'Mid-range ($500-$1000)', 'Premium (>$1000)']
df['Price Segment'] = pd.cut(df['Price (USD $)'], bins=bins, labels=labels)

screen_price_counts = df.groupby(['Screen Size', 'Price Segment']).size().reset_index(name='Count')

plt.figure(figsize=(10,6))
sns.barplot(
    x='Screen Size',
    y='Count',
    hue='Price Segment',
    data=screen_price_counts,
    palette=['#29AB87', '#FFEF00', '#FF2400']
)

plt.title("Screen Size Popularity Across Price Segments")
plt.xlabel("Screen Size (inches)")
plt.ylabel("Number of Laptops")
plt.xticks(rotation=45)
plt.legend(title="Price Segment")
plt.show()
