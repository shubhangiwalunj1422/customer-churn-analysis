import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from Features import create_features

def train_model(df):

    df = create_features(df)

    X = df.drop(columns=[
        'customer_id', 'signup_date',
        'churn_date', 'churn_reason', 'churn'
    ], errors='ignore')

    y = (
        df['churn'].astype(str)
        .str.strip().str.lower()
        .map({'no': 0, 'yes': 1})
    )

    X = pd.get_dummies(X, drop_first=True, dtype=int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2,
        random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42,
        class_weight='balanced'
    )

    model.fit(X_train, y_train)

    joblib.dump(model, "../models/best_churn_model.pkl")

    return model, X_test, y_test