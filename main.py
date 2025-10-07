import json
import os

ARQUIVO_DADOS = "students.json"

def carregar_estudantes():
    if not os.path.exists(ARQUIVO_DADOS):
        return []
    with open(ARQUIVO_DADOS, "r") as f:
        return json.load(f)

def salvar_estudantes(estudantes):
    with open(ARQUIVO_DADOS, "w") as f:
        json.dump(estudantes, f, indent=4, ensure_ascii=False)

def adicionar_estudante():
    estudantes = carregar_estudantes()
    id_estudante = input("Digite o ID do estudante: ").strip()
    if any(e["id"] == id_estudante for e in estudantes):
        print("O ID do estudante já existe.")
        return
    nome = input("Digite o nome do estudante: ").strip()
    idade = input("Digite a idade do estudante: ").strip()
    turma = input("Digite a turma do estudante: ").strip()
    estudante = {
        "id": id_estudante,
        "nome": nome,
        "idade": idade,
        "turma": turma
    }
    estudantes.append(estudante)
    salvar_estudantes(estudantes)
    print("Estudante cadastrado com sucesso.")

def listar_estudantes():
    estudantes = carregar_estudantes()
    if not estudantes:
        print("Nenhum estudante cadastrado.")
        return
    print("\nEstudantes Cadastrados:")
    for e in estudantes:
        print(f"ID: {e['id']}, Nome: {e['nome']}, Idade: {e['idade']}, Turma: {e['turma']}")
    print()

def atualizar_estudante():
    estudantes = carregar_estudantes()
    id_estudante = input("Digite o ID do estudante para atualizar: ").strip()
    for e in estudantes:
        if e["id"] == id_estudante:
            print(f"Nome atual: {e['nome']}")
            novo_nome = input("Digite o novo nome (deixe em branco para manter): ").strip()
            if novo_nome:
                e["nome"] = novo_nome
            print(f"Idade atual: {e['idade']}")
            nova_idade = input("Digite a nova idade (deixe em branco para manter): ").strip()
            if nova_idade:
                e["idade"] = nova_idade
            print(f"Turma atual: {e['turma']}")
            nova_turma = input("Digite a nova turma (deixe em branco para manter): ").strip()
            if nova_turma:
                e["turma"] = nova_turma
            salvar_estudantes(estudantes)
            print("Estudante atualizado com sucesso.")
            return
    print("ID do estudante não encontrado.")

def deletar_estudante():
    estudantes = carregar_estudantes()
    id_estudante = input("Digite o ID do estudante para deletar: ").strip()
    novos_estudantes = [e for e in estudantes if e["id"] != id_estudante]
    if len(novos_estudantes) == len(estudantes):
        print("ID do estudante não encontrado.")
        return
    salvar_estudantes(novos_estudantes)
    print("Estudante deletado com sucesso.")

def main():
    while True:
        print("Sistema de Cadastro de Estudantes")
        print("1. Adicionar Estudante")
        print("2. Listar Estudantes")
        print("3. Atualizar Estudante")
        print("4. Deletar Estudante")
        print("5. Sair")
        escolha = input("Digite sua opção (1-5): ").strip()
        if escolha == "1":
            adicionar_estudante()
        elif escolha == "2":
            listar_estudantes()
        elif escolha == "3":
            atualizar_estudante()
        elif escolha == "4":
            deletar_estudante()
        elif escolha == "5":
            print("Encerrando o programa.")
            break
        else:
            print("Opção inválida. Por favor, digite um número entre 1 e 5.")
        print()

if __name__ == "__main__":
    main()
