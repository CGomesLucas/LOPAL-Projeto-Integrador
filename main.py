from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.ler_dados import read_data
import pandas as pd

app = FastAPI(title="Automatização de Processos Logísiticos")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"message": "Hello World!"}

@app.get("/produtos")
def obter_produtos():
    try:
        df = pd.read_excel('data_relatorio/Relatorio_Produtos_Limpos.xlsx', sheet_name='Produtos')
        df['Codigo'] = df['Codigo'].astype(str)
        return df.to_dict(orient='records')
    except Exception as e:
        return {"erro": str(e)}

