
# Model Evaluation Report

## 1. Project Details
**Project Name:** Customer Churn Analysis and Prediction System  
**Organization:** TeKVora Infotech  
**Project ID:** TVI-DS-001

## 2. Models Used
1. Logistic Regression
2. Random Forest Classifier
3. Tuned Random Forest Classifier

## 3. Model Performance

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 76.96% | 73.66% |
| ROC-AUC | 74.51% | 73.65% |
| Churn Precision | 59% | 47% |
| Churn Recall | 25% | 39% |
| Churn F1-Score | 36% | 43% |

## 4. Cross-Validation
Random Forest was evaluated using 5-fold cross-validation.

**Average Accuracy:** 74.60%

## 5. Hyperparameter Tuning
GridSearchCV was used to find the best Random Forest parameters.

- Best n_estimators: 200
- Best max_depth: 10
- Best F1-Score: 50.27%

## 6. Tuned Model Performance

- Accuracy: 69%
- Churn Precision: 43%
- Churn Recall: 69%
- Churn F1-Score: 53%

## 7. Confusion Matrix

**Tuned Random Forest:**

```text
[[832 372]
 [125 277]]
```

## 8. Conclusion
The tuned Random Forest model achieved a churn recall of 69%, compared to 39% in the initial Random Forest model.

Although accuracy decreased, the tuned model identifies more customers who are likely to churn. Therefore, it can be useful for customer retention activities.

## Model Comparison – Feature Engineered Random Forest

| Metric | Old Random Forest | New Random Forest |
|---|---:|---:|
| Accuracy | 73.66% | 68.80% |
| Churn Recall | 39.00% | 63.18% |
| Churn F1 Score | - | 50.35% |
| ROC-AUC | 73.65% | 73.20% |

### Conclusion

The new feature-engineered Random Forest model achieved lower accuracy but improved churn recall from 39% to 63.18%.

This means the new model can identify more customers who are likely to churn. However, it also produces more false positive predictions. Since identifying potential churn customers is important, the new model provides better churn detection.