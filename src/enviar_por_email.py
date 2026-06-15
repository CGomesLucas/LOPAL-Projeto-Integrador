import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email.encoders import encode_base64
import os
from limpar_dados import LimparDados

def enviar_email_com_anexo():
    meu_email = "cruzlucasads1@gmail.com"
    minha_senha_app = "ccpt vmrk kvzw nwae"
    email_destino = "cruzlucasads1@gmail.com"
    caminho_arquivo = "data_relatorio/Relatorio_Produtos_Limpos.xlsx"
    
    msg = MIMEMultipart()
    msg['From'] = meu_email
    msg['To'] = email_destino
    msg['Subject'] = "Relatório de Automação de Processos Logísticos Atualizado"
    
    corpo_email = "Olá,\n\nSegue em anexo o relatório de de automatização de processos logísticos."
    msg.attach(MIMEText(corpo_email, 'plain'))
    
    if os.path.exists(caminho_arquivo):
        with open(caminho_arquivo, "rb") as anexo:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(anexo.read())
            
        encode_base64(part)
        part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(caminho_arquivo)}")
        msg.attach(part)
    else:
        print("Arquivo não encontrado.")
        return

    try:
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)

        server.login(meu_email, minha_senha_app)
        server.sendmail(meu_email, email_destino, msg.as_string())
        server.quit()
        print("E-mail enviado com sucesso!")
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    enviar_email_com_anexo()