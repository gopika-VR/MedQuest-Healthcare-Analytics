import pandas as pd
from pathlib import Path

# Locate CSV folder
folder = Path("Data/CSV")

# Find original CSV file
files = [
    file for file in folder.glob("*.csv")
    if file.name != "cleaned_patient_data.csv"
]

if not files:
    print("CSV file not found!")
    exit()

# Load dataset
df = pd.read_csv(files[0])

print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)

# Remove unnecessary column
df = df.drop(columns=["Unnamed: 0"], errors="ignore")

# Remove extra spaces
df.columns = df.columns.str.strip()

# Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Handle missing values
df["transcription"] = df["transcription"].fillna("Not Available")
df["keywords"] = df["keywords"].fillna("Not Available")

# Check duplicate records
print("\nDuplicates before cleaning:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Clean specialty names
df["medical_specialty"] = df["medical_specialty"].str.strip()

# Check cleaned dataset
print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nDuplicates after cleaning:", df.duplicated().sum())
print("Final dataset shape:", df.shape)

# Save cleaned CSV
df.to_csv(
    folder / "cleaned_patient_data.csv",
    index=False
)

print("\nData cleaned and saved successfully!")