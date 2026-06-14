import pandas as pd
import openpyxl
from openpyxl.styles import Font
from limpar_dados import LimparDados

def exportar_para_excel():
    print("Limpador iniciado. Processando dados...")
    limpador = LimparDados()
    
    limpador.validar_codigos_produtos()
    limpador.validar_produtos_duplicados()
    
    df = limpador.dados
    
    # Criamos a nova coluna calculando o preço total disponível de cada produto
    df['Valor_Total_Disponivel'] = df['Qtde_Disponivel'] * df['Preco']
    
    # Criamos o arquivo do Excel (.xlsx)
    wb = openpyxl.Workbook()
    
    # -------------------------------------------------------------
    # 1. ABA DE DASHBOARD (Resumo do Estoque)
    # -------------------------------------------------------------
    ws_dash = wb.active
    ws_dash.title = "Dashboard"
    ws_dash.views.sheetView[0].showGridLines = True  # Mantém as linhas de grade normais do Excel
    
    # Cálculos para o Dashboard
    total_produtos_unicos = len(df)
    total_qtd_disponivel = df['Qtde_Disponivel'].sum()
    total_qtd_reservada = df['Qtde_Reservada'].sum()
    preco_total_estoque = df['Valor_Total_Disponivel'].sum() # Soma dos valores disponíveis totais
    
    # Escrevendo as métricas de forma simples e direta (Título na coluna B, Valor na coluna C)
    ws_dash['B2'] = "Métrica de Controle"
    ws_dash['B2'].font = Font(name='Arial', size=11, bold=True)
    ws_dash['C2'] = "Valor Atual"
    ws_dash['C2'].font = Font(name='Arial', size=11, bold=True)
    
    ws_dash['B3'] = "Quantidade Total de Produtos (Únicos)"
    ws_dash['C3'] = total_produtos_unicos
    ws_dash['C3'].number_format = '#,##0'
    
    ws_dash['B4'] = "Quantidade Total de Produtos em Estoque (Disponíveis)"
    ws_dash['C4'] = total_qtd_disponivel
    ws_dash['C4'].number_format = '#,##0'
    
    ws_dash['B5'] = "Quantidade Total de Produtos Reservados"
    ws_dash['C5'] = total_qtd_reservada
    ws_dash['C5'].number_format = '#,##0'
    
    ws_dash['B6'] = "Preço Total em Estoque"
    ws_dash['C6'] = preco_total_estoque
    ws_dash['C6'].number_format = 'R$ #,##0.00'
    ws_dash['C6'].font = Font(name='Arial', size=11, bold=True)
    
    # -------------------------------------------------------------
    # 2. ABA DOS PRODUTOS
    # -------------------------------------------------------------
    ws_data = wb.create_sheet(title="Produtos")
    ws_data.views.sheetView[0].showGridLines = True
    
    # Cabeçalho da tabela com a nova coluna incluída
    headers = ['Codigo', 'Produto', 'Qtde_Disponivel', 'Qtde_Reservada', 'Preco', 'Valor_Total_Disponivel']
    ws_data.append(headers)
    
    # Aplica negrito apenas no cabeçalho dos produtos
    for cell in ws_data[1]:
        cell.font = Font(name='Arial', size=11, bold=True)
        
    # Insere as linhas respeitando exatamente a ordem original do seu CSV
    for index, row in df.iterrows():
        ws_data.append([
            row['Codigo'],
            row['Produto'],
            row['Qtde_Disponivel'],
            row['Qtde_Reservada'],
            row['Preco'],
            row['Valor_Total_Disponivel']
        ])
        
    # Formatação rápida de números na aba de produtos para ficar legível
    for row in ws_data.iter_rows(min_row=2, max_row=len(df)+1):
        row[0].number_format = '@'            # Mantém zeros à esquerda no Código
        row[2].number_format = '#,##0'        # Qtde_Disponivel
        row[3].number_format = '#,##0'        # Qtde_Reservada
        row[4].number_format = 'R$ #,##0.00'  # Preço Unitário
        row[5].number_format = 'R$ #,##0.00'  # Valor_Total_Disponivel (Preço total do produto)

    # Auto-ajuste de largura simples para o Excel não cortar nenhum número
    for ws in [ws_dash, ws_data]:
        for col in ws.columns:
            max_len = max(len(str(cell.value or '')) for cell in col)
            col_letter = openpyxl.utils.get_column_letter(col[0].column)
            ws.column_dimensions[col_letter].width = max_len + 4

    # Salva o arquivo na sua pasta de dados
    output_path = 'data_relatorio/Relatorio_Produtos_Limpos.xlsx'
    wb.save(output_path)
    print(f"Planilha intuitiva gerada com sucesso em: '{output_path}'")

if __name__ == "__main__":
    exportar_para_excel() 