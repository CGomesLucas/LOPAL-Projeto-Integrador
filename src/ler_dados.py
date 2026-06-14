import sys
import codecs
import pandas as pd

sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

caminho_csv = 'data/Produtos.csv'

def read_data():
    df = pd.read_csv(
        caminho_csv,
        sep=';',
        encoding='utf-8',
        decimal=',',
        dtype={
            'Codigo': str,
            'Produto': str,
            'Qtde_Disponivel': int,
            'Qtde_Reservada': int,
            'Preco': float
            })

    return df
