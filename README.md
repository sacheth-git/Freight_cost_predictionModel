                                                        Vendor Freight Cost Portal

This project implements an end-to-end machine learning system designed to support finance teams by predicting expected freight costs for vendor invoices

Business Objectives:
 The primary business problem addressed is invoice cost leakage and audit risk management.Freight is a non-trivial component of the "landed cost" of goods, and manual reviews are time-consuming and difficult to scale
This portal enables finance teams to:
  * Predict Freight Costs: Automatically estimate delivery fees based on invoice amounts.
  * Identify Overcharges: Detect discrepancies where actual vendor charges significantly deviate from model predictions.
  * Support Budgeting: Improve financial forecasting and vendor negotiations with data-driven insights

Tech Stack
* Language: Python
* Database: SQLite (Relational database used for historical invoice and purchase data)
* Machine Learning: Scikit-Learn (Linear Regression, Decision Trees, Random Forest)
* Web Framework: Streamlit (UI/UX)
* Data Handling: Pandas, NumPy, seaborn
* Model Persistence: Joblib

Model Performance:
  The system evaluates multiple models to identify the most accurate solution for freight estimation
* Best Fit Model: Linear Regression
* Key Feature: Invoice Dollars (found to be highly correlated with freight costs at ~96%)
* Accuracy: Achieved an R² score of approximately 97%
* Key Insight: Analysis revealed that bulk orders typically result in lower freight costs per unit compared to smaller quantities

Project Link: https://freight-estimator.streamlit.app/



















