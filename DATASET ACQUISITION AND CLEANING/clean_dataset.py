import pandas as pd

# Load the original dataset
df = pd.read_csv("Revenues_Used_by_States_for_Highways.csv")

# Show first lines 
print("\n=== PREVIEW ===")
print(df.head())

# Check null values 
print("\n=== NULL VALUES ===")
print(df.isnull().sum())

# Convert 'Receipts' to numbers
df['Receipts'] = pd.to_numeric(df['Receipts'], errors='coerce')
df['Receipts'] = df['Receipts'].fillna(0)

# Remove unnecessary columns
if 'Unnamed: 0' in df.columns:
    df.drop(columns=['Unnamed: 0'], inplace=True)

# save clean dataset 
df.to_csv("highway_revenues.csv", index=False)
print("\n=== CLEANING COMPLETE ===")
