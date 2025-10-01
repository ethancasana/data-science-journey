import pandas as pd

# Create a simple dataset
data = {
    "Name": ["Alice", "Bob", "Charlie", "Diana"],
    "Age": [24, 30, 22, 27],
    "Score": [88, 92, 79, 85]
}

# Turn it into a DataFrame
df = pd.DataFrame(data)

# Print the DataFrame
print("📊 DataFrame:")
print(df)

# Compute some quick stats
print("\n📈 Summary statistics:")
print(df.describe())

# Filter example: everyone over 25
print("\n👥 People older than 25:")
print(df[df["Age"] > 25])
