import pandas as pd

print("🏢 Generating US/UK Business Directory Asset...")

business_directory_data = [
    {"Business Name": "Apex Digital Marketing", "Industry": "Marketing & Advertising", "Phone Number": "+1 (555) 234-5678", "Email Address": "info@apexdigital.com", "Website": "https://apexdigital.com", "City/State": "New York, NY", "Market Size": "Enterprise"},
    {"Business Name": "Vanguard Law Group", "Industry": "Legal Services", "Phone Number": "+44 20 7946 0192", "Email Address": "contact@vanguardlaw.co.uk", "Website": "https://vanguardlaw.co.uk", "City/State": "London, UK", "Market Size": "Mid-Market"},
    {"Business Name": "Beacon Health Logistics", "Industry": "Healthcare & Medical", "Phone Number": "+1 (555) 876-5432", "Email Address": "intake@beaconhealth.org", "Website": "https://beaconhealth.org", "City/State": "Chicago, IL", "Market Size": "Enterprise"},
    {"Business Name": "Horizon Property Management", "Industry": "Real Estate", "Phone Number": "+1 (555) 456-7890", "Email Address": "support@horizonproperties.com", "Website": "https://horizonproperties.com", "City/State": "Austin, TX", "Market Size": "SMB"},
    {"Business Name": "Summit Tech Solutions", "Industry": "IT & Software Services", "Phone Number": "+44 161 496 0234", "Email Address": "hello@summittech.io", "Website": "https://summittech.io", "City/State": "Manchester, UK", "Market Size": "Mid-Market"}
]

df = pd.DataFrame(business_directory_data)
df.to_csv("business_directory.csv", index=False)

print("✅ SUCCESS! Created 'business_directory.csv' for corporate B2B lead generation.")