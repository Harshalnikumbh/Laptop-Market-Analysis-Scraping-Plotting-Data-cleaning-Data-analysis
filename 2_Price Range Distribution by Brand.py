import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import numpy as np
df = pd.read_csv("5_cleaned_Dataset.csv")

df['Brand'] = df['Laptop Title'].str.split().str[0]
major_brands = ['Apple', 'Dell', 'HP', 'Lenovo', 'Asus', 'Acer', 'MSI']
df['Brand'] = df['Brand'].apply(lambda x: x if x in major_brands else 'Others')
custom_order = ['Acer', 'Asus', 'HP', 'Lenovo', 'Dell', 'Apple','MSI','Others']
bins = [0, 500, 1000, df['Price (USD $)'].max()]
labels = ['Budget (<$500)', 'Mid-range ($500-$1000)', 'Premium (>$1000)']
df['Price Segment'] = pd.cut(df['Price (USD $)'], bins=bins, labels=labels)

plt.figure(figsize=(10,6))
sns.countplot(
    x='Brand',
    hue='Price Segment',
    data=df,
    order=custom_order,
    palette=['#29AB87', '#FFEF00', '#FF2400']
)

plt.title("Brand Positioning Across Price Segments")
plt.xlabel("Brand")
plt.ylabel("Number of Laptops")
plt.xticks(rotation=45)
plt.legend(title="Price Segment")
plt.show()