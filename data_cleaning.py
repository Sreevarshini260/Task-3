import pandas as pd

df = pd.read_excel("raw_data.xlsx")

print("Original Data:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Name"] = df["Name"].fillna("Unknown")
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Save cleaned data
df.to_excel("cleaned_data.xlsx", index=False)

print("\nData cleaned successfully")
print(df)