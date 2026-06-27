import joblib
import os
from data_preprocessing import load_vendor_invoice_data, prepare_feature, split_data
from modeling_evaluation import (train_linear_regression, train_decision_tree, 
                                      train_random_forest, evaluate_model)

DB_PATH = 'Data/inventory.db'
MODEL_DIR = 'models/'

def main():
    df = load_vendor_invoice_data(DB_PATH)
    X, y = prepare_feature(df)
    X_train, X_test, y_train, y_test = split_data(X, y)

    lr_model = train_linear_regression(X_train, y_train)
    dt_model = train_decision_tree(X_train, y_train)
    rf_model = train_random_forest(X_train, y_train)


    best_model = lr_model 
    
    
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)
    
    model_path = os.path.join(MODEL_DIR, 'predict_freight_model.pkl')
    joblib.dump(best_model, model_path)
    print(f"Best model saved to {model_path}")

if __name__ == "__main__":
    main()