import requests
import logging

logger = logging.getLogger(__name__)


APP_ID = "eb3943a1"
APP_KEY = "0d31256deb5ad218ee5dad971cb5765a"

def buscar_vagas_remotive(termo="python"):
    vagas_formatadas = []
    

    url = "https://api.adzuna.com/v1/api/jobs/br/search/1"
    
    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "results_per_page": 50,
        "what": termo,
        "content-type": "application/json"
    }
    
    try:
        response = requests.get(url, params=params)
        
        if response.status_code != 200:
            logger.error(f"Erro na API Adzuna ({response.status_code}): {response.text}")
            return []
            
        dados = response.json()
        results = dados.get("results", [])
        

        cargos_proibidos = ["pleno", "senior", "sênior", "lead", "gerente", "manager", "architect", "arquiteto", "especialista"]
        
        for item in results:
            titulo = item.get("title", "")
            titulo_lower = titulo.lower()
            

            tem_tecnologia = termo.lower() in titulo_lower
            

            e_experiente = any(proibido in titulo_lower for proibido in cargos_proibidos)
            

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
                    "data_coleta": item.get("created")
                }
                vagas_formatadas.append(vaga)
            
        logger.info(f"{len(vagas_formatadas)} vagas de entrada/júnior encontradas no Brasil para '{termo}'.")
        return vagas_formatadas

    except Exception as e:
        logger.error(f"Erro ao processar requisição da Adzuna para '{termo}': {e}")
        return []