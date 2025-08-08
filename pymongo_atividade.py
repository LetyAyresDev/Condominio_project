from pymongo_get_database import get_database
from datetime import datetime
from bson.objectid import ObjectId

db = get_database()
moradores = db["moradores"]
visitantes = db["visitantes"]
funcionarios = db["funcionarios"]


# INSERT
def inserir_morador():
    nome = input("Nome do morador: ")
    apartamento = int(input("Número do apartamento: "))
    data_str = input("Data da mudança (YYYY-MM-DD): ")
    telefone = input("Telefone: ")
    
    morador = {
        "nome": nome,
        "apartamento": apartamento,
        "data_mudanca": datetime.strptime(data_str, "%Y-%m-%d"),
        "telefone": telefone
    }
    
    moradores.insert_one(morador)
    print("Morador inserido com sucesso!")

# FIND
def buscar_moradores():
    for m in moradores.find():
        print(m)

# UPDATE
def atualizar_morador(nome, novo_apto):
    moradores.update_one(
        {"nome": nome},
        {"$set": {"apartamento": novo_apto}}
    )

# DELETE
def deletar_morador(nome):
    moradores.delete_one({"nome": nome})


# INSERT
def inserir_visitante():
    nome = input("Nome do visitante: ")
    data_str = input("Data da visita (YYYY-MM-DD): ")
    telefone = input("Telefone: ")
    morador_id = input("ID do morador: ")  # ID do morador já cadastrado
    
    visitante = {
        "nome": nome,
        "data_visita": datetime.strptime(data_str, "%Y-%m-%d"),
        "telefone": telefone,
        "morador_id": ObjectId(morador_id)
    }
    
    visitantes.insert_one(visitante)
    print("Visitante inserido com sucesso!")

# FIND
def buscar_visitantes():
    for v in visitantes.find():
        print(v)

# UPDATE
def atualizar_visitante(nome, novo_telefone):
    visitantes.update_one(
        {"nome": nome},
        {"$set": {"telefone": novo_telefone}}
    )

# DELETE
def deletar_visitante(nome):
    visitantes.delete_one({"nome": nome})

from datetime import datetime

# INSERT
def inserir_funcionario():
    nome = input("Nome do funcionário: ")
    cargo = input("Cargo: ")
    telefone = input("Telefone: ")
    data_str = input("Data de admissão (YYYY-MM-DD): ")

    funcionario = {
        "nome": nome,
        "cargo": cargo,
        "telefone": telefone,
        "data_admissao": datetime.strptime(data_str, "%Y-%m-%d")
    }

    funcionarios.insert_one(funcionario)
    print("Funcionário inserido com sucesso!")

# FIND
def buscar_funcionarios():
    for f in funcionarios.find():
        print(f)

# UPDATE
def atualizar_funcionario(nome, novo_cargo):
    funcionarios.update_one(
        {"nome": nome},
        {"$set": {"cargo": novo_cargo}}
    )

# DELETE
def deletar_funcionario(nome):
    funcionarios.delete_one({"nome": nome})


# Exemplo de chamada
if __name__ == "__main__":
    inserir_morador()
    #buscar_visitantes()
    #atualizar_funcionario("João Silva", "Faxineiro")
    #deletar_morador("Felipe Santos")