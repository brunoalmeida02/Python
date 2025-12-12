import json
import os

ARQUIVO = "cadastros.json"

def carregar_dados():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_dados(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)


def cadastrar(dados):
    print("\n=== Novo Cadastro ===")

    nome = input("Nome: ")
    email = input("Email: ")
    telefone = input("Telefone: ")

    usuario = {
        "nome": nome,
        "email": email,
        "telefone": telefone
    }


    dados.append(usuario)
    salvar_dados(dados)
    print("\nUsuario cadastrado com sucesso!\n")

