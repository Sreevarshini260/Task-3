import pandas as pd

data = {
    "Name": ["John", "Mary", "John", None, "David"],
    "Age": [25, 30, 25, 28, None],
    "City": ["New York", "London", "New York", "Paris", "Tokyo"]
}

df = pd.DataFrame(data)

df.to_excel("raw_data.xlsx", index=False)

print("Raw dataset created successfully")