import requests
from bs4 import BeautifulSoup
import pandas as pd

print("🚀 Fetching the World's Largest Companies...")

# The specific Wikipedia URL you searched for
url = "https://en.wikipedia.org/wiki/List_of_largest_companies_by_revenue"
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

try:
    response = requests.get(url, headers=headers, timeout=15)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Target the 'wikitable' class specifically
    table = soup.find('table', {'class': 'wikitable'})
    
    company_data = []

    # Loop through rows, skipping the header
    for row in table.find_all('tr')[1:]:
        cols = row.find_all('td')
        if len(cols) >= 4:
            # Column 1 = Name, Column 2 = Industry, Column 3 = Revenue
            name = cols[0].text.strip()
            industry = cols[1].text.strip()
            revenue = cols[2].text.strip()
            
            company_data.append({
                "Company Name": name,
                "Industry": industry,
                "Revenue (USD Millions)": revenue
            })

    # Save to a UNIQUE filename
    df = pd.DataFrame(company_data)
    df.to_csv("top_companies.csv", index=False)
    
    print(f"✅ SUCCESS! Created 'top_companies.csv' with {len(company_data)} companies.")

except Exception as e:
    print(f"❌ Something went wrong: {e}")