import logging
import re

import requests

from config.settings import ADZUNA_APP_ID, ADZUNA_APP_KEY

logger = logging.getLogger(__name__)

URL_ADZUNA = "https://api.adzuna.com/v1/api/jobs/br/search/1"

CARGOS_PROIBIDOS = [
    "pleno", "senior", "sênior", "lead", "gerente",
    "manager", "architect", "arquiteto", "especialista",
]


def contem_termo(termo, texto):
    """Procura o termo como palavra inteira (evita 'c' casar com qualquer título,
    'java' casar com 'javascript' ou 'go' com 'algoritmo')."""
    padrao = r"(?<![\w+#])" + re.escape(termo) + r"(?![\w+#])"
    return re.search(padrao, texto) is not None


def buscar_vagas_adzuna(termo="python"):
    vagas_formatadas = []

    params = {
        "app_id": ADZUNA_APP_ID,
        "app_key": ADZUNA_APP_KEY,
        "results_per_page": 50,
        "what": termo,
        "content-type": "application/json",
    }

    try:
        response = requests.get(URL_ADZUNA, params=params, timeout=15)

        if response.status_code != 200:
            logger.error(f"Erro na API Adzuna ({response.status_code}): {response.text}")
            return []

        dados = response.json()
        results = dados.get("results", [])

        for item in results:
            titulo = item.get("title", "")
            titulo_lower = titulo.lower()

            tem_tecnologia = contem_termo(termo.lower(), titulo_lower)
            e_experiente = any(cargo in titulo_lower for cargo in CARGOS_PROIBIDOS)

            if tem_tecnologia and not e_experiente:
                empresa_obj = item.get("company", {})
                nome_empresa = empresa_obj.get("display_name", "Desconhecida")

                local_obj = item.get("location", {})
                local_vaga = local_obj.get("display_name", "Brasil")

                vaga = {
                    "titulo": titulo,
                    "empresa": nome_empresa,
                    "tecnologias": [termo],
                    "local": local_vaga,
                    "url_vaga": item.get("redirect_url"),
                    "data_coleta": item.get("created"),
                }
                vagas_formatadas.append(vaga)

        logger.info(f"{len(vagas_formatadas)} vagas encontradas no Brasil para '{termo}'.")
        return vagas_formatadas

    except Exception as e:
        logger.error(f"Erro ao processar requisição da Adzuna para '{termo}': {e}")
        return []


# Alias temporário: o main.py ainda importa o nome antigo.
# Quando trocar o import no main.py para buscar_vagas_adzuna, pode apagar esta linha.
buscar_vagas_remotive = buscar_vagas_adzuna
