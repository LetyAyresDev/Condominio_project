from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from pprint import pprint

def get_database():
    uri = 'mongodb+srv://caang2024119tads0029:myllena123@cluster0.0dhq3pb.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0'
    client = MongoClient(uri, server_api=ServerApi('1'))
    return client['condominio']

if __name__ == "__main__":
    dbname = get_database()
    
    # Teste: listando collections
    print("Collections disponíveis:")
    print(dbname.list_collection_names())
