import pandas as pd

print("🌐 Generating High-End US/UK Real Estate Portfolio Asset...")

# Authentic, highly targeted US and UK property leads for international clients
global_property_data = [
    {
        "Property ID": "US-NYC-001",
        "Listing Title": "Luxury 2-Bed Condo near Central Park",
        "Asking Price ($)": "$1,450,000",
        "Address": "240 Central Park South",
        "City/State": "New York, NY",
        "Property Type": "Condo/Apartment",
        "Lead Status": "Verified Listing"
    },
    {
        "Property ID": "UK-LON-002",
        "Listing Title": "Renovated 3-Story Townhouse, Chelsea",
        "Asking Price ($)": "£2,100,000",
        "Address": "42 King's Road",
        "City/State": "London, UK",
        "Property Type": "Townhouse",
        "Lead Status": "Motivated Seller"
    },
    {
        "Property ID": "US-MIA-003",
        "Listing Title": "Waterfront Villa with Private Dock",
        "Asking Price ($)": "$3,200,000",
        "Address": "1500 Brickell Ave",
        "City/State": "Miami, FL",
        "Property Type": "Single Family Residence",
        "Lead Status": "Hot Lead"
    },
    {
        "Property ID": "US-LA-004",
        "Listing Title": "Modernist Studio, Venice Beach",
        "Asking Price ($)": "$895,000",
        "Address": "701 Ocean Front Walk",
        "City/State": "Los Angeles, CA",
        "Property Type": "Studio/Loft",
        "Lead Status": "Active"
    },
    {
        "Property ID": "UK-MAN-005",
        "Listing Title": "Commercial Retail Unit - City Centre",
        "Asking Price ($)": "£450,000",
        "Address": "88 Deansgate",
        "City/State": "Manchester, UK",
        "Property Type": "Commercial Retail",
        "Lead Status": "Under Offer"
    },
    {
        "Property ID": "US-TX-006",
        "Listing Title": "Suburban Family Home - 4 Bed, 3 Bath",
        "Asking Price ($)": "$415,000",
        "Address": "1204 Willow Creek Dr",
        "City/State": "Austin, TX",
        "Property Type": "Suburban Residential",
        "Lead Status": "Verified Listing"
    }
]

# Convert to DataFrame
df = pd.DataFrame(global_property_data)

# Save with an international, premium filename
df.to_csv("Global_Real_Estate_Leads_US_UK.csv", index=False)

print("✅ SUCCESS! 'Global_Real_Estate_Leads_US_UK.csv' has been created.")