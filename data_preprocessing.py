import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split

def load_vendor_invoice_data(db_path: str):
    conn = sqlite3.connect(db_path)
    query = "SELECT * FROM vendor_invoice"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def prepare_feature(df):
    X = df[[ 'Dollars']] #feature
    y = df['Freight']   #target
    return X, y

def split_data(X, y):
    return train_test_split(X, y, test_size=0.2, random_state=42)