import pandas as pd

# Load raw dataset
df = pd.read_csv(r"W:\SQL\DBMS project\StressLevelDataset_0.csv")

# Drop fully duplicated rows only 
df = df.drop_duplicates(keep="first")# keeps the first occurrence

# Handle missing values
df = df.dropna(subset=["stress_level"])

# Fill missing numeric columns with median
num_cols = df.select_dtypes(include=["int64", "float64"]).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

# Fill missing categorical columns with mode
cat_cols = df.select_dtypes(include=["object"]).columns
for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Standardize categorical values 
df[cat_cols] = df[cat_cols].apply(lambda x: x.str.strip().str.lower())

# Ensure stress_level is numeric
df["stress_level"] = pd.to_numeric(df["stress_level"], errors="coerce")
df["stress_level"] = df["stress_level"].fillna(df["stress_level"].median())

# Save cleaned dataset
df.to_csv("stress_dataset_cleaned.csv", index=False)

print("Dataset is Cleaned!!")
print(f"Rows before: {len(pd.read_csv(r'W:\SQL\DBMS project\StressLevelDataset_0.csv'))}, Rows after: {len(df)}")
