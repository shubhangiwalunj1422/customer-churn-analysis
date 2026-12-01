import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from Features import create_features
from evalute import evaluate_model

def train_model(df):

    y = df['churn'].astype(str).str.strip().str.lower().map({
        'no': 0, 'yes': 1
    })

    valid = y.notna()
    df = df.loc[valid].copy()
    y = y.loc[valid]

    train_df, test_df, y_train, y_test = train_test_split(
        df, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    train_df = create_features(train_df)
    test_df = create_features(test_df)

    drop_cols = [
        'customer_id', 'signup_date',
        'churn_date', 'churn_reason', 'churn'
    ]

    X_train = train_df.drop(columns=drop_cols, errors='ignore')
    X_test = test_df.drop(columns=drop_cols, errors='ignore')

    X_train = pd.get_dummies(X_train, drop_first=True, dtype=int)
    X_test = pd.get_dummies(X_test, drop_first=True, dtype=int)

    X_test = X_test.reindex(columns=X_train.columns, fill_value=0)

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        class_weight='balanced',
        random_state=42
    )

    model.fit(X_train, y_train)

    joblib.dump(model, '../models/best_churn_model.pkl')
    evaluate_model(model, X_test, y_test)

    return model, X_test, y_test


if __name__ == "__main__":
    df = pd.read_csv("../data/processed/customer_churn_cleaned.csv")
    train_model(df)