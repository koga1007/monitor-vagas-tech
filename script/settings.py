import os
from dotenv import load_dotenv
from pymongo import MongoClient


load_dotenv()

URI = os.getenv("URI")
DB_NAME = "monitor_vagas"
COLLECTION_NAME = "vagas_tech"

def conectar_mongo():
    try:
        client = MongoClient(URI)
        db = client[DB_NAME]
        return db
    except Exception as e:
        print(f"Erro ao conectar ao MongoDB: {e}")
        return None
