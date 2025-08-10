import pandas as pd

# CLEANING THE DATASET

def standardize_date(date_str):
    """
    Convert a date string to MM/DD/YYYY format.
    Supports:
        - mm/dd/yyyy
        - dd/mm/yyyy (if first part > 12)
        - dd-mm-yyyy
    """
    if '-' in date_str:
        # Assume dd-mm-yyyy for hyphen-separated dates.
        dt = pd.to_datetime(date_str, format='%d-%m-%Y')
    elif '/' in date_str:
        parts = date_str.split('/')
        # If first part > 12, it's likely dd/mm/yyyy.
        if int(parts[0]) > 12:
            dt = pd.to_datetime(date_str, format='%d/%m/%Y')
        else:
            dt = pd.to_datetime(date_str, format='%m/%d/%Y')
    else:
        # Fallback: try the default parser.
        dt = pd.to_datetime(date_str)
    return dt.strftime('%m/%d/%Y')

# Load the dataset
df = pd.read_csv('initial_dataset.csv', encoding='utf-8')

# Remove duplicates
df = df.drop_duplicates()

# Drop rows with missing values
df = df.dropna()

# Apply the standardization function to the Order_Date column
df['Order_Date'] = df['Order_Date'].apply(standardize_date)

# Save the cleaned dataset
df.to_csv('intial_dataset_cleaned.csv', index=False, encoding='utf-8')

print ("Data cleaning done successfuly")

