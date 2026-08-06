# config/settings.py
import os
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

URI = os.getenv("URI")
DB_NAME = "monitor_vagas"
COLLECTION_NAME = "vagas_tech"