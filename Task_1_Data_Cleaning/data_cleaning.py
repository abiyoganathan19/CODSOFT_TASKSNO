
import pandas as pd

# Load the dataset
df = pd.read_csv("Dataset/SampleSuperstore.csv")

# Display first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION:")
print(df.info())

# Display number of rows and columns
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns)

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Check duplicates again
print("\nDUPLICATES AFTER CLEANING:")
print(df.duplicated().sum())

# Display cleaned dataset shape
print("\nCLEANED DATASET SHAPE:")
print(df.shape)

# Check data types
print("\nDATA TYPES BEFORE CONVERSION:")
print(df.dtypes)


# Check data types
print("\nDATA TYPES:")
print(df.dtypes)

# Check column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())


# Check data types again
print("\nDATA TYPES AFTER CONVERSION:")
print(df.dtypes)

# Save cleaned dataset
df.to_csv("Dataset/Cleaned_Superstore.csv", index=False)

print("\nCleaned dataset saved successfully!")
# Verify cleaned dataset
cleaned_df = pd.read_csv("Dataset/Cleaned_Superstore.csv")

print("\nFINAL VERIFICATION")
print("Total Rows:", len(cleaned_df))
print("Total Columns:", len(cleaned_df.columns))
print("Missing Values:", cleaned_df.isnull().sum().sum())
print("Duplicate Rows:", cleaned_df.duplicated().sum())