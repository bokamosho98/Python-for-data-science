#  Load and explore the dataset
import pandas as pd

try:
    df = pd.read_csv(file_path)
    print("File loaded successfully!")
except:
    print("File not found.")

# Show the first 5 rows to explore the data
print(df.head())

# Show some info about the dataset
print(df.info())

# Show basic statistics
print(df.describe())


# Explore the dataset
print("Number of rows and columns:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nInformation about the dataset:")
print(df.info())

print("\nFirst few rows of data:")
print(df.head())

#  Describe the dataset
print("Summary statistics of the dataset:")
print(df.describe())

print("\nChecking for missing values:")
print(df.isnull().sum())

#  Clean the dataset

# Remove any duplicate rows
df = df.drop_duplicates()
print("Duplicates removed (if there were any).")

# Fill missing values with 0 or 'Unknown' (depending on type)
df = df.fillna(0)
print("Missing values filled with 0.")

# Check again if any missing values remain
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Save the cleaned dataset
cleaned_path = "C:\\Users\\JMASH-ONLINESERVICE\\OneDrive - Eduvos\\Desktop\\python_project\\cleaned_customers.csv"
df.to_csv(cleaned_path, index=False)
print("Cleaned dataset saved successfully at:", cleaned_path)

