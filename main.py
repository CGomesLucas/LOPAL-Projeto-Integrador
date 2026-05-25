from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.ler_dados import read_data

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
    return {"message": ""}

@app.get("/csv")
def read_csv():

    return read_data()
