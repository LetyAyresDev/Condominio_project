from pymongo_get_database import get_database
from bson.objectid import ObjectId

dbname = get_database()
colecao_visitantes = dbname["visitantes"]
colecao_moradores = dbname['moradores']

#Utilizando a integração por referência

visitante = {
    "nome": "João Lima",
    "data_visita":"2025-08-06T20:00:00.000+00:00",
    "telefone":"(86) 96666-8667",
    "morador_id":ObjectId("65412abc894524cf88637001")
}

# Inserir o visitante no banco
colecao_visitantes.insert_one(visitante)

resultado = colecao_visitantes.find_one(visitante)
print(resultado)

# Pegar o ID do morador referenciado
morador_id = visitante.get("morador_id")
    
# Buscar o morador correspondente
morador = colecao_moradores.find_one({"_id": morador_id})
    
# Exibir o nome do morador (ou todos os dados se quiser)
if morador:
    print("Visitando o morador:", morador["nome"])
else:
    print("Morador não encontrado!")
