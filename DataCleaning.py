import numpy as np
import pandas as pd

# Load dataset
df = pd.read_csv("cleaned.csv")

# Display first 5 rows
df.head()

# Dataset information
df.info()

# Statistical summary
df.describe()

# Check missing values
df.isnull().sum()

# Check duplicate records
df.duplicated().sum()

# Check data types
df.dtypes

# Filling Missing Values
df['ship_city'] = df['ship_city'].fillna('Unknown')
df['ship_state'] = df['ship_state'].fillna('Unknown')
df['ship_country'] = df['ship_country'].fillna('Unknown')
df['ship_postal_code'] = df['ship_postal_code'].fillna(0)

df['courier_status'] = df['courier_status'].fillna('Cancelled')
df['amount'] = df['amount'].fillna(0)

# Verify missing values
df[['ship_city',
    'ship_state',
    'ship_country',
    'ship_postal_code',
    'courier_status',
    'amount']].isnull().sum()

# Check Order Status Distribution
df['status'].value_counts()

#Simplify Status Categories
def simplify_status(status):
    if status == 'Cancelled':
        return 'Cancelled'
    elif 'Delivered' in status:
        return 'Delivered'
    elif 'Returned' in status:
        return 'Returned'
    elif 'Pending' in status:
        return 'Pending'
    elif 'Shipped' in status:
        return 'In Transit'
    else:
        return status

df['status_group'] = df['status'].apply(simplify_status)

#Count Simplified Status
df['status_group'].value_counts()

#Check Date Column Type
print(df['date'].dtype)

# Create Date Features
# If your date column is not already in datetime format, first run:

df['date'] = pd.to_datetime(df['date'])

df['Month'] = df['date'].dt.month_name()

df['Month_No'] = df['date'].dt.month
df['Year'] = df['date'].dt.year
df['Day'] = df['date'].dt.day_name()
df['Quarter'] = df['date'].dt.quarter

#Display All Column Names
print(df.columns.tolist())