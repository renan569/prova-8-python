import os

# Obtém o diretório atual onde o script está sendo executado
diretorio_atual = os.getcwd()  # opcional — apenas para mostrar onde está rodando

print(f"📂 Listando arquivos e pastas em: {diretorio_atual}\n")

# Lista todos os arquivos e pastas no diretório atual
itens = os.listdir()

# Exibe cada item da lista individualmente
for item in itens:
    print(item)
