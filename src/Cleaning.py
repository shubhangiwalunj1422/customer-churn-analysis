def clean_data(df):
    df = df.copy()
    df = df.drop_duplicates()

    for col in df.select_dtypes(include='object').columns:
        df[col] = df[col].str.strip()

    if 'churn' in df.columns:
        churn = df['churn'].astype(str).str.strip().str.lower()
        df['churn'] = churn.replace({
            'yes': 'Yes', 'y': 'Yes', '1': 'Yes',
            'no': 'No', 'n': 'No', '0': 'No'
        })

    for col in ['avg_resolution_hrs', 'avg_weekly_usage_hrs', 'nps_score', 'age']:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].median())

    for col in ['city', 'payment_method']:
        if col in df.columns and not df[col].mode().empty:
            df[col] = df[col].fillna(df[col].mode()[0])

    valid_age = df.loc[df['age'].between(18, 75), 'age'].median()
    df.loc[~df['age'].between(18, 75), 'age'] = valid_age

    valid_tenure = df.loc[df['tenure_months'] >= 0, 'tenure_months'].median()
    df.loc[df['tenure_months'] < 0, 'tenure_months'] = valid_tenure

    valid_usage = df.loc[df['avg_weekly_usage_hrs'] <= 168, 'avg_weekly_usage_hrs'].median()
    df.loc[df['avg_weekly_usage_hrs'] > 168, 'avg_weekly_usage_hrs'] = valid_usage

    valid_charges = df.loc[df['monthly_charges'] <= 2000, 'monthly_charges'].median()
    df.loc[df['monthly_charges'] > 2000, 'monthly_charges'] = valid_charges

    return df