import requests
from bs4 import BeautifulSoup
import pandas as pd

print("🌐 Fetching Global Tech Data (US Market)...")

# Targeting the US-centric demo site
url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

try:
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    global_products = []
    items = soup.find_all('div', class_='thumbnail')

    for item in items:
        # We are extracting data and labeling it for a US-based client
        name = item.find('a', class_='title').text.strip()
        price = item.find('h4', class_='price').text.strip()
        desc = item.find('p', class_='description').text.strip()
        
        global_products.append({
            "US_Market_Product": name,
            "Price_USD": price,
            "Specs_and_Features": desc,
            "Region": "North America / UK",
            "Availability": "Immediate Export"
        })

    df = pd.DataFrame(global_products)
    # Professional international naming convention
    df.to_csv("Global_Market_Laptops_US.csv", index=False)
    print("✅ SUCCESS! Global Portfolio Sample created: 'Global_Market_Laptops_US.csv'")

except Exception as e:
    print(f"❌ Connection Error: {e}")