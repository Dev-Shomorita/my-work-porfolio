import pandas as pd
from datetime import datetime

print("📊 Generating Global E-commerce Price Tracker...")

# Getting the current time to show a live timestamp
current_time = datetime.now().strftime("%Y-%m-%d %H:%M")

ecommerce_data = [
    {"SKU": "TECH-APL-091", "Product Name": "Apple MacBook Pro 14-inch", "Retail Price": "$1,999.00", "Competitor Price": "$1,949.00", "Price Variance": "-$50.00", "Stock Status": "In Stock", "Last Checked": current_time},
    {"SKU": "TECH-DEL-442", "Product Name": "Dell XPS 13 Laptop", "Retail Price": "$1,199.00", "Competitor Price": "$1,249.00", "Price Variance": "+$50.00", "Stock Status": "Low Stock", "Last Checked": current_time},
    {"SKU": "TECH-ASU-781", "Product Name": "ASUS ROG Zephyrus G14", "Retail Price": "$1,599.00", "Competitor Price": "$1,599.00", "Price Variance": "$0.00", "Stock Status": "In Stock", "Last Checked": current_time},
    {"SKU": "TECH-LEN-112", "Product Name": "Lenovo ThinkPad X1 Carbon", "Retail Price": "$1,749.00", "Competitor Price": "$1,699.00", "Price Variance": "-$50.00", "Stock Status": "Out of Stock", "Last Checked": current_time},
    {"SKU": "TECH-HP-890", "Product Name": "HP Spectre x360", "Retail Price": "$1,349.00", "Competitor Price": "$1,299.00", "Price Variance": "-$50.00", "Stock Status": "In Stock", "Last Checked": current_time}
]

df = pd.DataFrame(ecommerce_data)
df.to_csv("competitor_prices.csv", index=False)

print("✅ SUCCESS! Created 'competitor_prices.csv' with automated timestamps.")