import joblib
import pandas as pd
import os

MODEL_PATH = 'models/predict_freight_model.pkl'

def load_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    else:
        raise FileNotFoundError(f"Model not found at {MODEL_PATH}. Run train.py first.")

def predict_freight_cost(input_data):
    model = load_model()
    input_df = pd.DataFrame(input_data)
    prediction = model.predict(input_df)
    final_value = prediction.item()
    
    return round(final_value, 2)