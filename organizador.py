import os 
import shutil
import sys

def organizar(diretorio):
    formatos = {
    "Imagens": [".jpg", ".png", ".svg"],
    "Documentos": [".pdf", ".docx", ".txt"],
    "Compactados": [".zip", ".rar", ".7z"],
}


    if not os.path.isdir(diretorio):
        print(f"Erro: O caminho '{diretorio}' não é válido.")
        return


    for arquivo in os.listdir(diretorio):    
        caminho_completo = os.path.join(diretorio, arquivo)

        if os.path.isdir(caminho_completo) or arquivo == sys.argv[0]:
            continue

        extensao = os.path.splitext(arquivo)[1].lower()

        for pasta, extensoes in formatos.items():
            if extensao in extensoes:
                pasta_destino = os.path.join(diretorio, pasta)
                os.makedirs(pasta_destino, exist_ok=True)

                try:
                    shutil.move(caminho_completo, os.path.join(pasta_destino, arquivo))
                    print(f"{arquivo} movido para {pasta} ")
                except Exception as e:
                    print(f"Erro ao mover {arquivo}: {e} ")

if __name__ == "__main__":
    alvo = sys.argv[1] if len(sys.argv) > 1 else "."
    organizar(alvo)          



           
