import json
from multiprocessing import Value
import os

ARQUIVO = "gastos.json"

# Carrega os gastos salvos ao iniciar o programa para manter a persistência correta


def carregar_gastos():
    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except json.JSONDecodeError:
            return []
    return []


gastos = carregar_gastos()

categorias = [
    "alimentação",
    "transporte",
    "moradia",
    "saúde",
    "educação",
    "lazer",
    "vestuário",
    "tecnologia",
    "casa",
    "cuidados pessoais",
    "presentes e doações",
    "outros"
]


def salvar_gasto():
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(gastos, arquivo, indent=4, ensure_ascii=False)


def adicionar_gasto():
    descricao = input("Digite a descrição do gasto: ")
    try:
        valor = float(input("Digite o valor: "))
        if valor <= 0:
            print("Erro: Digite um número positivo!")
            return
    except ValueError:
        print("Erro: Digite um valor numérico válido!")
        return

    categoria = input(f"Digite a categoria {categorias}: ").lower()
    if categoria not in categorias:
        print("Aviso: Categoria não consta na lista oficial, mas será salva.")

    data = input("Digite a data (AAAA/MM/DD): ")

    # Define o ID com base no total de gastos salvos para evitar duplicidade
    novo_id = max([g['id'] for g in gastos], default=0) + 1

    novo_gasto = {
        "id": novo_id,
        "descricao": descricao,
        "valor": valor,
        "categoria": categoria,
        "data": data
    }

    gastos.append(novo_gasto)
    salvar_gasto()
    print("Gasto adicionado com sucesso!")


def listar_gastos():
    if not gastos:
        print("Nenhum gasto cadastrado!")
        return

    print("\n========= LISTA DE GASTOS =========")
    for gasto in gastos:
        print(f"\nID: {gasto['id']}")
        print(f"Descrição: {gasto['descricao']}")
        print(f"Valor: R$ {gasto['valor']:.2f}")
        print(f"Categoria: {gasto['categoria']}")
        print(f"Data: {gasto['data']}")
        print("-" * 35)


def editar_gasto():
    print("\n--- EDITAR GASTO ---")
    listar_gastos()
    if not gastos:
        return

    try:
        id_editar = int(input("Digite o ID do gasto que deseja editar: "))
    except ValueError:
        print("Erro: Digite um ID válido!")
        return

    gasto_encontrado = None
    for g in gastos:
        if g['id'] == id_editar:
            gasto_encontrado = g
            break

    if not gasto_encontrado:
        print("Erro: Gasto com esse ID não foi encontrado.")
        return

    print(
        f"Editando gasto: {gasto_encontrado['descricao']} (R$ {gasto_encontrado['valor']:.2f})")
    nova_desc = input("Nova descrição (deixe em branco para manter): ")
    novo_val = input("Novo valor (deixe em branco para manter): ")
    nova_cat = input("Nova categoria (deixe em branco para manter): ")
    nova_data = input("Nova data (deixe em branco para manter): ")

    if nova_desc.strip():
        gasto_encontrado['descricao'] = nova_desc
    if novo_val.strip():
        try:
            gasto_encontrado['valor'] = float(novo_val)
        except ValueError:
            print("Valor inválido ignorado, mantendo o anterior.")
    if nova_cat.strip():
        gasto_encontrado['categoria'] = nova_cat.lower()
    if nova_data.strip():
        gasto_encontrado['data'] = nova_data

    salvar_gasto()
    print("Gasto atualizado com sucesso!")

def excluir_gasto():
    print("--- EXCLUIR GASTO ---")
    listar_gastos()
    if not gastos:
        return
    
    try:
        id_excluir = int(input("Digite o ID do gasto que deseja excluir: "))
    except ValueError:
        print("Erro: Digite um ID válido!")
        return

    gasto_encontrado = None
    for g in gastos:
        if g['id'] == id_excluir:
            gasto_encontrado = g
            break
    
    if not gasto_encontrado:
        print("Erro: Esse ID não foi encontrado.")
        return

    confirmar = input(f"Tem certeza que deseja excluir '{gasto_encontrado['descricao']}' (R$ {gasto_encontrado['valor']:.2f})? (s/n): ").lower
    if confirmar == "s":
        


def menu():
    print("========= MENU DE GASTOS =========")

    while True:
        print()
        print("1 - Adicionar")
        print("2 - Listar")
        print("3 - Editar")
        print("4 - Excluir")
        print("5 - Resumo")
        print("0 - Sair")

        try:
            selecionar = int(input("Escolha uma opção: "))
        except ValueError:
            print("Erro. Digite uma opção válida da lista!")
            continue

        if selecionar == 1:
            adicionar_gasto()
        elif selecionar == 2:
            listar_gastos()
        elif selecionar == 3:
            editar_gasto()
        elif selecionar == 4:
            print("Função de excluir ainda não implementada.")
        elif selecionar == 5:
            print("Função de resumo ainda não implementada.")
        elif selecionar == 0:
            print("Saindo...")
            break
        else:
            print("Opção inválida. Selecione corretamente!")


if __name__ == "__main__":
    menu()
