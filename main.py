# Importa as bibliotecas necessárias
import os
import tkinter as tk
from tkinter import filedialog
import hashlib
import json

# Cria janela do tkinter e esconde ela
root = tk.Tk()
root.withdraw()

# Solicita ao usuário para selecionar uma pasta
print("Selecione a pasta para verificar.")
folder = filedialog.askdirectory()

# Inicializa dicionário vazio para armazenar os hashes
hashes = {}

print()
print(f"Pasta {folder} selecionada.")
print()

# Lista todos os arquivos na pasta selecionada
files = os.listdir(folder)

# Pergunta ao usuário qual operação deseja realizar
opcao = int(input("Digite 1 para salvar estado da pasta ou 2 para verificar alteraçõoes: "))

# Opção 1: Criar baseline (salvar estado atual da pasta)
if opcao == 1:
    # Loop através de cada arquivo na pasta
    for file in files:
            # Cria caminho completo do arquivo
            file_name = os.path.join(folder,file)
            # Obtém tamanho do arquivo
            file_size = os.path.getsize(file_name)
            # Obtém data de modificação do arquivo
            modified_time = os.path.getmtime(file_name)
            # Verifica se é um arquivo (não pasta)
            if os.path.isfile(file_name):
                # Abre arquivo em modo binário para leitura
                with open(file_name, "rb") as name:
                    # Cria objeto MD5 hash
                    h = hashlib.md5()
                    # Lê conteúdo do arquivo
                    binary_data = name.read()
                    # Atualiza o hash com os dados do arquivo
                    h.update(binary_data)
                    # Converte hash para formato hexadecimal
                    hex_hash = h.hexdigest()
                    # Armazena informações do arquivo no dicionário
                    hashes[file] = {"hash": hex_hash, "size": file_size, "modified": modified_time}
            else:
                print(f"{file} não é um arquivo")
    
    # Salva o dicionário de hashes em arquivo JSON
    with open("dados.json", "w") as file:
        json.dump(hashes, file, indent=4)
    print("Estado salvo com sucesso em arquivo json.")

# Opção 2: Verificar alterações comparando com baseline
elif opcao == 2:
    # Tenta carregar o arquivo JSON com baseline anterior
    try:
        with open("dados.json", "r") as file:
             data = json.load(file)
    except FileNotFoundError:
        print("Erro: O arquivo 'dados.json' não foi encontrado.")
        exit()
    except json.JSONDecodeError:
        print("Erro: Falha ao decodar dados do arquivo (Formato invalido).")
        exit()
    
    # Escaneia a pasta novamente para obter estado atual
    for file in files:
        file_name = os.path.join(folder,file)
        file_size = os.path.getsize(file_name)
        modified_time = os.path.getmtime(file_name)
        if os.path.isfile(file_name):
            with open(file_name, "rb") as name:
                h = hashlib.md5()
                binary_data = name.read()
                h.update(binary_data)
                hex_hash = h.hexdigest()
                hashes[file] = {"hash": hex_hash, "size": file_size, "modified": modified_time}
        else:
            print(f"{file} não é um arquivo")
    
    # Verifica arquivos deletados (estavam no baseline mas não estão mais)
    for file in data:
        if file not in hashes:
            print(f"Arquivo {file} foi deletado.")
    
    # Verifica arquivos adicionados (não estavam no baseline mas estão agora)
    for file in hashes:
        if file not in data:
            print(f"Arquivo {file} foi adicionado.")
    
    # Verifica arquivos modificados (estão em ambos mas com hash diferente)
    for file in data:
        if file in hashes:
            if data[file]["hash"] != hashes[file]["hash"]:
                print(f"O conteúdo do arquivo {file} foi alterado")