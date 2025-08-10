from pymongo_atividade import (
    inserir_morador, buscar_moradores, atualizar_morador, deletar_morador,
    inserir_visitante, buscar_visitantes, atualizar_visitante, deletar_visitante,
    inserir_funcionario, buscar_funcionarios, atualizar_funcionario, deletar_funcionario
)

def menu():
    while True:
        print("\n===== Sistema do Condomínio =====")
        print("1 - Inserir Morador")
        print("2 - Listar Moradores")
        print("3 - Atualizar Morador")
        print("4 - Deletar Morador")
        print("5 - Inserir Visitante")
        print("6 - Listar Visitantes")
        print("7 - Atualizar Visitante")
        print("8 - Deletar Visitante")
        print("9 - Inserir Funcionário")
        print("10 - Listar Funcionários")
        print("11 - Atualizar Funcionário")
        print("12 - Deletar Funcionário")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            inserir_morador()
        elif opcao == "2":
            buscar_moradores()
        elif opcao == "3":
            nome = input("Nome do morador a atualizar: ")
            novo_apto = int(input("Novo número do apartamento: "))
            atualizar_morador(nome, novo_apto)
        elif opcao == "4":
            nome = input("Nome do morador a deletar: ")
            deletar_morador(nome)
        elif opcao == "5":
            inserir_visitante()
        elif opcao == "6":
            buscar_visitantes()
        elif opcao == "7":
            nome = input("Nome do visitante a atualizar: ")
            novo_tel = input("Novo telefone: ")
            atualizar_visitante(nome, novo_tel)
        elif opcao == "8":
            nome = input("Nome do visitante a deletar: ")
            deletar_visitante(nome)
        elif opcao == "9":
            inserir_funcionario()
        elif opcao == "10":
            buscar_funcionarios()
        elif opcao == "11":
            nome = input("Nome do funcionário a atualizar: ")
            novo_cargo = input("Novo cargo: ")
            atualizar_funcionario(nome, novo_cargo)
        elif opcao == "12":
            nome = input("Nome do funcionário a deletar: ")
            deletar_funcionario(nome)
        elif opcao == "0":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida, tente novamente!")

if __name__ == "__main__":
    menu()
