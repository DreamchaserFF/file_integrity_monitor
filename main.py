# Get folder from user
import os
import tkinter as tk
from tkinter import filedialog
import hashlib
import json

root = tk.Tk()
root.withdraw()
print("Selecione a pasta para verificar.")
folder = filedialog.askdirectory()
hashes = {}

print()
print(f"Pasta {folder} selecionada.")
print()

files = os.listdir(folder)


opcao = int(input("Digite 1 para salvar estado da pasta ou 2 para verificar alteraçõoes: "))

if opcao == 1:

    for file in files:
            file_name = os.path.join(folder,file)
            file_size = os.path.getsize(file_name)
            modified_time = os.path.getmtime(file_name)
            if os.path.isfile(file_name):
                with open(file_name, "rb") as name:
                    h = hashlib.md5()
                    binary_data = name.read()
                    h.update(binary_data)
                    hex_hash = h.hexdigest() #turn it to hexdecimal
                    hashes[file] = {"hash": hex_hash, "size": file_size, "modified": modified_time}
            else:
                print(f"{file} não é um arquivo")
                
    with open("dados.json", "w") as file:
        json.dump(hashes, file, indent=4)

    print("Estado salvo com sucesso em arquivo json.")

elif opcao == 2:

    try:
        with open("dados.json", "r") as file:
             data = json.load(file)

    except FileNotFoundError:
        print("Erro: O arquivo 'dados.json' não foi encontrado.")
    except json.JSONDecodeError:
        print("Erro: Falha ao decodar dados do arquivo (Formato invalido).")

    for file in files:
        file_name = os.path.join(folder,file)
        file_size = os.path.getsize(file_name)
        modified_time = os.path.getmtime(file_name)
        if os.path.isfile(file_name):
            with open(file_name, "rb") as name:
                h = hashlib.md5()
                binary_data = name.read()
                h.update(binary_data)
                hex_hash = h.hexdigest() #turn it to hexdecimal
                hashes[file] = {"hash": hex_hash, "size": file_size, "modified": modified_time}
        else:
            print(f"{file} não é um arquivo")

    for file in data:
        if file not in hashes:
            print(f"Arquivo {file} foi deletado.")
        else:
            continue

    for file in hashes:
        if file not in data:
            print(f"Arquivo {file} foi adicionado.")
        else:
            continue

    for file in data:
        if file in hashes:
            
            if data[file]["hash"] != hashes[file]["hash"]:
                print(f"O conteúdo do arquivo {file} foi alterado")
            else:
                print(f"O conteúdo do arquivo {file} não foi alterado.")



