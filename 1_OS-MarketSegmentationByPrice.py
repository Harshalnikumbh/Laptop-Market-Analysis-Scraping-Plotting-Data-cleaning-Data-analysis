import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import numpy as np
df = pd.read_csv("5_cleaned_Dataset.csv")
def categorize_os(os):
    os = os.lower()
    if "windows" in os:
        return "Windows"
    elif "mac" in os:
        return "macOS"
    elif "linux" in os or "endless" in os:
        return "Linux"
    else:
        return "Others"
df['OS_Category'] = df['Operating System'].apply(categorize_os)

bins = [0, 500, 1000, df['Price (USD $)'].max()]
labels = ['Budget (<$500)', 'Mid-range ($500-$1000)', 'Premium (>$1000)']
df['Price Segment'] = pd.cut(df['Price (USD $)'], bins=bins, labels=labels)

palette_dict = {
    'Windows': '#0078D7',  
    'macOS': '#B8B8B8',    
    'Linux': '#000000',   
    'Others': '#2E7D32'
}
plt.figure(figsize=(8,5))
sns.countplot(
    x='Price Segment',
    hue='OS_Category',
    data=df,
    palette=palette_dict
)
plt.title("Operating System Distribution Across Market Segments")
plt.xlabel("Market Segment")
plt.ylabel("Number of Laptops")
plt.legend(title="Operating System",loc="upper left")
plt.show()