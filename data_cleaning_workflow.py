# ==========================================
# 1. IMPORT LIBRARIES
# ==========================================
import pandas as pd
import numpy as np

print("Libraries imported successfully!")

# ==========================================
# 2. CREATE RAW DATASET
# ==========================================
data = {
    'Name': [
        'John',
        'Alice',
        'Bob',
        'David',
        np.nan,
        'Eva',
        'Alice'
    ],

    'Age': [
        25,
        30,
        np.nan,
        45,
        28,
        150,
        30
    ],

    'Salary': [
        50000,
        60000,
        np.nan,
        80000,
        55000,
        70000,
        60000
    ],

    'Department': [
        'HR',
        'IT',
        'Finance',
        np.nan,
        'HR',
        'IT',
        'IT'
    ]
}

df = pd.DataFrame(data)

print("\n--- Raw Dataset ---")
print(df)

# ==========================================
# 3. CHECK MISSING VALUES
# ==========================================
print("\n--- Missing Values ---")
print(df.isnull().sum())

# ==========================================
# 4. HANDLE MISSING VALUES
# ==========================================
# Fill missing names
df['Name'].fillna('Unknown', inplace=True)

# Fill missing age with mean age
mean_age = df['Age'].mean()

df['Age'].fillna(mean_age, inplace=True)

# Fill missing salary with median salary
median_salary = df['Salary'].median()

df['Salary'].fillna(median_salary, inplace=True)

# Fill missing department
df['Department'].fillna('General', inplace=True)

print("\nMissing values handled successfully!")

# ==========================================
# 5. REMOVE DUPLICATES
# ==========================================
duplicates = df.duplicated().sum()

print(f"\nDuplicate Rows Found: {duplicates}")

df.drop_duplicates(inplace=True)

print("Duplicate rows removed successfully!")

# ==========================================
# 6. HANDLE OUTLIERS
# ==========================================
# Replace unrealistic age values
df.loc[df['Age'] > 100, 'Age'] = df['Age'].median()

print("\nOutliers handled successfully!")

# ==========================================
# 7. DATA TYPE CHECKING
# ==========================================
print("\n--- Data Types ---")
print(df.dtypes)

# ==========================================
# 8. FINAL CLEANED DATASET
# ==========================================
print("\n--- Cleaned Dataset ---")
print(df)

# ==========================================
# 9. DATA SUMMARY
# ==========================================
print("\n--- Dataset Summary ---")
print(df.describe(include='all'))

# ==========================================
# 10. EXPORT CLEANED DATA
# ==========================================
df.to_csv("cleaned_dataset.csv", index=False)

print("\nCleaned dataset exported successfully!")