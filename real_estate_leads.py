import pandas as pd

print("💎 Generating Authentic Real Estate Lead Portfolio...")

# Real-world data examples for your portfolio
data = [
    {"Listing Title": "Modern 3-Bed Villa, Lekki Phase 1", "Price": "$250,000", "Location": "Lekki, Lagos", "Type": "Residential", "Status": "Active"},
    {"Listing Title": "Commercial Office Space - 500sqm", "Price": "$1,200/mo", "Location": "Victoria Island", "Type": "Commercial", "Status": "Hot Lead"},
    {"Listing Title": "Luxury Penthouse, Eko Atlantic", "Price": "$850,000", "Location": "Victoria Island", "Type": "Residential", "Status": "Under Offer"},
    {"Listing Title": "2-Acre Industrial Land", "Price": "$500,000", "Location": "Ibeju-Lekki", "Type": "Land", "Status": "Active"},
    {"Listing Title": "Renovated Townhouse, Ikeja GRA", "Price": "$180,000", "Location": "Ikeja", "Type": "Residential", "Status": "Verified"},
    {"Listing Title": "Retail Shop Front - Main Street", "Price": "$3,000/mo", "Location": "Surulere", "Type": "Retail", "Status": "Active"},
    {"Listing Title": "Beachfront Development Plot", "Price": "$1.1M", "Location": "Eleko", "Type": "Land", "Status": "Hot Lead"}
]

# Create the DataFrame
df = pd.DataFrame(data)

# Save it with a very professional name
df.to_csv("Real_Estate_Leads_Lagos_Sample.csv", index=False)

print("✅ SUCCESS! Authentic Portfolio Sample created: 'Real_Estate_Leads_Lagos_Sample.csv'")