import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def read_data():
    csv_path = BASE_DIR / "data" / "Produtos.csv"
    
    df = pd.read_csv(csv_path)
    
    return {"csv": df.to_dict(orient="records")}



    