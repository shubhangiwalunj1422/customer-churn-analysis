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

## 6. Latest Model Performance

- Accuracy: 68.24%
- Churn Precision: 41%
- Churn Recall: 63%
- Churn F1-Score: 50%
- ROC-AUC: 73.05%

## 7. Confusion Matrix

**Latest Random Forest:**

[[843 361]
 [149 253]]


## 8. Conclusion

The latest Random Forest model achieved 68.24% accuracy and 63% churn recall. The model identifies more potential churn customers, although it also produces some false positive predictions. It can support customer retention activities by identifying customers who may be likely to churn.