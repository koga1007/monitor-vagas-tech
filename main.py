# main.py
import pandas as pd
from scraper.api_client import buscar_vagas_remotive
from core.database import salvar_vagas_por_tecnologia

tecnologias = ["python", "javascript", "java", "c#", "php", "ruby", "go", "c", "c++"]

for tech in tecnologias:
    print(f"\n========================================")
    print(f" TABELA DE VAGAS PARA: {tech.upper()}")
    print(f"========================================")
    
    # Busca as vagas da tecnologia atual
    vagas = buscar_vagas_remotive(tech)
    
    if vagas:
        # Transforma a lista de dicionários em um DataFrame do Pandas para exibir
        df = pd.DataFrame(vagas)
        df_tabela = df[["titulo", "empresa", "local"]].copy()
        df_tabela.columns = ["Título da Vaga", "Empresa", "Local"]
        
        print(df_tabela.to_string(index=False))
        
        # Salva a lista de vagas no MongoDB associada à tecnologia
        salvar_vagas_por_tecnologia(vagas, tech)
    else:
        print(f"Nenhuma vaga encontrada para {tech}.")