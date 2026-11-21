import pandas as pd

def create_features(df):

    df = df.copy()

    df['tickets_per_month'] = df['support_tickets_6m'] / 6

    df['price_per_usage_hour'] = (
        df['monthly_charges'] /
        (df['avg_weekly_usage_hrs'] * 4.345).replace(0, 1)
    )

    df['tenure_band'] = pd.cut(
        df['tenure_months'],
        bins=[0, 6, 12, 24, 48, float('inf')],
        labels=['0-6', '6-12', '12-24', '24-48', '48+']
    )

    usage_score = df['avg_weekly_usage_hrs'].rank(pct=True)
    device_score = df['num_devices'].rank(pct=True)
    login_score = 1 - df['last_login_days_ago'].rank(pct=True)

    df['engagement_score'] = (
        (usage_score + device_score + login_score) / 3 * 100
    ).round(2)

    return df