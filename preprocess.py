import pandas as pd

# Load dataset
data = pd.read_csv("dataset/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Remove unnecessary customer ID
data.drop("customerID", axis=1, inplace=True)

# Convert TotalCharges into numeric values
data["TotalCharges"] = pd.to_numeric(
    data["TotalCharges"], errors="coerce"
)

# Check missing values
print("Missing values before cleaning:")
print(data.isnull().sum())

# Remove rows with missing values
data.dropna(inplace=True)

# Check duplicate records
print("\nDuplicate records:", data.duplicated().sum())

# Remove duplicates
data.drop_duplicates(inplace=True)

# Display cleaned dataset
print("\nCleaned Dataset:")
print(data.head())

print("\nFinal Dataset Shape:")
print(data.shape)

# Save cleaned dataset
data.to_csv("dataset/cleaned_customer_churn.csv", index=False)

print("\nCleaned dataset saved successfully!")