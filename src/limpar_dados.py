from ler_dados import read_data

class LimparDados:
    def __init__(self):
        self.dados = read_data()

    def validar_codigos_produtos(self):
        tem_duplicatas = self.dados['Codigo'].duplicated().any()

        if tem_duplicatas:
            print("A coluna 'Codigo' contém códigos duplicados.")
            self.dados = self.dados.drop_duplicates(subset='Codigo', keep='first')
        else:
            print("A coluna 'Codigo' não contém códigos duplicados.")
        
        return tem_duplicatas
    
    def validar_produtos_duplicados(self):
        tem_duplicatas = self.dados['Produto'].duplicated().any()

        if tem_duplicatas:
            print("A coluna 'Produto' contém produtos duplicados.")
            self.dados = self.dados.drop_duplicates(subset='Produto', keep='first')
        else:
            print("A coluna 'Produto' não contém produtos duplicados.")
        
        return tem_duplicatas
    
    def validar_produtos_disponiveis(self):
        produtos_disponiveis = self.dados[self.dados['Qtde_Disponivel'] < 0]

        if not produtos_disponiveis.empty:
            print("Não há produtos disponíveis.")
        else:
            print("Há produtos disponíveis.")
        
        return not produtos_disponiveis.empty
    
    def validar_precos(self):
        precos_invalidos = self.dados[self.dados['Preco'] < 0]

        if not precos_invalidos.empty:
            print("Existem produtos com preços inválidos (negativos).")
        else:
            print("Todos os produtos têm preços válidos.")
        
        return not precos_invalidos.empty
    
example = LimparDados()
print(example.validar_codigos_produtos())
print(example.validar_produtos_duplicados())
print(example.validar_produtos_disponiveis())
print(example.validar_precos())

