
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score
)


def evaluate_model(model, X_test, y_test):

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    print("Accuracy:", accuracy_score(y_test, predictions))

    print("\nClassification Report:")
    print(classification_report(y_test, predictions))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    print("\nROC-AUC:", roc_auc_score(y_test, probabilities))

    results = pd.DataFrame({
        "Actual_Churn": y_test,
        "Predicted_Churn": predictions,
        "Churn_Probability": probabilities
    })

    results["Risk_Level"] = results["Churn_Probability"].apply(
        lambda x: "High Risk" if x >= 0.7
        else "Medium Risk" if x >= 0.4
        else "Low Risk"
    )

    results.to_csv(
        "../reports/Customer_Churn_Predictions.csv",
        index=False
    )

    print("\nPredictions CSV saved successfully!")

    return predictions
