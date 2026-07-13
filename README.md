# Unificador de PDFs em Python 🐍📄

Este é um script automatizado desenvolvido em Python para juntar múltiplos arquivos PDF localizados em uma mesma pasta em um único arquivo final unificado.

## 🚀 Funcionalidades
* Detecta automaticamente todos os arquivos `.pdf` ou `.PDF` no diretório de execução.
* Ignora o arquivo de saída gerado para evitar duplicações e loops.
* Ordena os arquivos de forma alfabética antes de realizar a união.
* Tratamento de erros integrado para fechar os processos com segurança caso ocorra alguma falha.

## 🛠️ Tecnologias Utilizadas
* **Python 3**
* **pypdf**: Biblioteca para manipulação de arquivos PDF.

## 💻 Como Executar o Projeto

1. Certifique-se de ter o Python instalado na sua máquina.
2. Instale as dependências necessárias executando o comando abaixo no terminal:
   ```bash
   pip install -r requirements.txt
