import pandas as pd

# Load dataset
data = pd.read_csv("dataset/WA_Fn-UseC_-Telco-Customer-Churn.csv")

print("CUSTOMER CHURN DATASET")

# Display first five rows
print(data.head())

# Display dataset information
print("\nDataset Information:")
data.info()

# Display dataset shape
print("\nDataset Shape:")
print(data.shape)

# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())