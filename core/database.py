# core/database.py
import logging
import pymongo
from config.settings import URI, DB_NAME, COLLECTION_NAME

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def salvar_vagas_por_tecnologia(vagas, tecnologia):
    if not vagas:
        return
    try:
        client = pymongo.MongoClient(URI)
        db = client[DB_NAME]
        colecao = db[COLLECTION_NAME]
        
        # Remove vagas antigas dessa mesma tecnologia para atualizar com dados novos
        colecao.delete_many({"tecnologias": {"$in": [tecnologia]}})
        
        # Insere a lista completa de vagas daquela tecnologia
        resultado = colecao.insert_many(vagas)
        logger.info(f"{len(resultado.inserted_ids)} vagas de '{tecnologia}' salvas com sucesso no MongoDB!")
    except Exception as e:
        logger.error(f"Erro ao salvar no MongoDB: {e}")
    finally:
        client.close()