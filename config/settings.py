# config/settings.py
import os
from dotenv import load_dotenv

load_dotenv()

URI = os.getenv("URI")
ADZUNA_APP_ID = os.getenv("ADZUNA_APP_ID")
ADZUNA_APP_KEY = os.getenv("ADZUNA_APP_KEY")
DB_NAME = "monitor_vagas"
COLLECTION_NAME = "vagas_tech"
