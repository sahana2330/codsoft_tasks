
import pandas as pd

# Import dataset
df = pd.read_csv("Data_Cleaning_Project/dataset.csv")

# Display original dataset
print("Original Dataset:")
print(df)

# Display first five records
print("\nFirst Five Records:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Step 2: Handle Missing Values

print("\nBefore Handling Missing Values:")
print(df.isnull().sum())

# Fill missing Age with mean
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Fill missing Marks with mean
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

# Display updated dataset
print("\nAfter Handling Missing Values:")
print(df)

# Check missing values again
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Step 3: Remove Duplicate Records

print("\nBefore Removing Duplicates:")
print("Duplicate count:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Display cleaned dataset
print("\nAfter Removing Duplicates:")
print(df)

# Check duplicates again
print("\nDuplicate count after cleaning:")
print(df.duplicated().sum())

# Step 4: Correct Inconsistent Data

print("\nBefore Standardization:")
print(df["Department"].value_counts())

# Convert department names to uppercase
df["Department"] = df["Department"].str.upper()

print("\nAfter Standardization:")
print(df["Department"].value_counts())

# Display updated dataset
print("\nFinal Dataset:")
print(df)


# Step 4: Correct Inconsistent Data

print("\nBefore Standardization:")
print(df["Department"].value_counts())

df["Department"] = df["Department"].str.upper()

print("\nAfter Standardization:")
print(df["Department"].value_counts())

print("\nFinal Dataset:")
print(df)


# Step 5: Save Cleaned Dataset

df.to_csv(
    "Data_Cleaning_Project/cleaned_dataset.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")
