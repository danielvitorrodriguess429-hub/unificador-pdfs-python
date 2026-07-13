import os
from pypdf import PdfWriter

def juntar_pdfs():
    merger = PdfWriter()
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    
    try:
        # Agora ele aceita tanto .pdf quanto .PDF
        arquivos = sorted([
            f for f in os.listdir(pasta_atual) 
            if (f.lower().endswith('.pdf') or f.upper().endswith('.PDF')) and f != "resultado_final.pdf"
        ])
        
        if not arquivos:
            print("Nenhum arquivo PDF encontrado nesta pasta.")
            print("Verifique se os arquivos sao realmente do tipo PDF.")
            return

        print(f"Encontrados {len(arquivos)} arquivos. Iniciando a uniao...")

        for arquivo in arquivos:
            caminho_completo = os.path.join(pasta_atual, arquivo)
            print(f"Inserindo: {arquivo}")
            merger.append(caminho_completo)

        arquivo_saida = os.path.join(pasta_atual, "resultado_final.pdf")
        merger.write(arquivo_saida)
        print(f"\nSucesso! Arquivo 'resultado_final.pdf' gerado nesta pasta.")
        
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
    finally:
        merger.close()

if __name__ == "__main__":
    juntar_pdfs()