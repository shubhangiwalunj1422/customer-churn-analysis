import pandas as pd

def clean_data(df):

    df = df.copy()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Clean text columns
    for col in df.select_dtypes(include='object').columns:
        df[col] = df[col].str.strip()

    # Standardize churn values
    if 'churn' in df.columns:
        df['churn'] = df['churn'].str.lower().replace({
            'yes': 'Yes',
            'y': 'Yes',
            'no': 'No',
            'n': 'No'
        })

    return df