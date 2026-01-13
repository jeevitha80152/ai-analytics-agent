import pandas as pd

def load_csv(file_path):
    print(f"📥 Loading data from {file_path}...")
    
    df = pd.read_csv(file_path)
    
    print("✅ Data loaded successfully!")
    print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
    
    return df
