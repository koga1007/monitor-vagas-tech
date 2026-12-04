# Monitor de Vagas Tech

Pipeline de dados que coleta vagas de tecnologia no Brasil pela API da Adzuna, filtra os cargos de nível pleno, sênior e liderança, salva o resultado no MongoDB e alimenta um dashboard no Power BI.

## Fluxo do projeto

```mermaid
flowchart LR
    A[API Adzuna] --> B[Python: coleta e filtro]
    B --> C[(MongoDB)]
    C --> D[Dashboard Power BI]
```

## Dashboard

Visão geral do painel construído no Power BI com as vagas coletadas:

![Dashboard do Power BI com vagas por linguagem de programação e por local](PowerBI-projeto.png)

O painel mostra:
- **Vagas por linguagem de programação**, em um gráfico de barras
- **Contagem de vagas por local**
- **Segmentação por título da vaga**, para filtrar os gráficos

## Tecnologias

- **Python**: `requests`, `pandas`, `pymongo`, `python-dotenv` e `logging`
- **API Adzuna**: fonte dos dados de vagas
- **MongoDB**: armazenamento das vagas coletadas
- **Power BI e Power Query**: visualização e dashboard

## Como funciona

1. O `main.py` percorre uma lista de tecnologias (Python, JavaScript, Java, C#, PHP, Ruby, Go, C e C++).
2. Para cada uma, o `scraper/api_client.py` consulta a API da Adzuna e retorna até 50 vagas.
3. Cada vaga passa por dois filtros:
   - o nome da tecnologia precisa aparecer **como palavra inteira** no título (assim `java` não casa com `javascript`);
   - títulos com cargos como pleno, sênior, lead, gerente, arquiteto ou especialista são descartados.
4. O `core/database.py` salva as vagas no MongoDB, substituindo as antigas da mesma tecnologia.
5. O Power BI lê os dados do banco para montar o dashboard.

## Estrutura do projeto

```
monitor-vagas-tech/
├── config/
│   └── settings.py       # lê as variáveis do arquivo .env
├── core/
│   └── database.py       # conexão e gravação no MongoDB
├── scraper/
│   └── api_client.py     # consulta e filtro das vagas na Adzuna
├── .env.example
├── .gitignore
├── main.py
├── PowerBI-projeto.png   # print do dashboard
├── requirements.txt
└── README.md
```

## Como executar

### Pré-requisitos

- Python 3.10 ou superior
- Uma conta gratuita na [Adzuna Developer](https://developer.adzuna.com/) para obter o `app_id` e o `app_key`
- Um cluster do MongoDB (por exemplo, no MongoDB Atlas)

### Passo a passo

1. Clone o repositório:

   ```bash
   git clone https://github.com/koga1007/monitor-vagas-tech.git
   cd monitor-vagas-tech
   ```

2. Crie e ative um ambiente virtual:

   ```bash
   python -m venv .venv

   # Windows
   .venv\Scripts\activate

   # Linux ou macOS
   source .venv/bin/activate
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Crie o arquivo `.env` na raiz do projeto, copiando o `.env.example`, e preencha com as suas credenciais:

   ```
   URI=mongodb+srv://<usuario>:<senha>@<seu-cluster>.mongodb.net/
   ADZUNA_APP_ID=seu_app_id
   ADZUNA_APP_KEY=sua_app_key
   ```

   > O arquivo `.env` está no `.gitignore` e **nunca deve ser enviado ao GitHub**.

5. Execute a coleta:

   ```bash
   python main.py
   ```

   O terminal mostra uma tabela de vagas para cada tecnologia, e os dados são salvos no MongoDB.

## Próximos passos

- Exigir termos de nível de entrada (`júnior`, `estágio`, `trainee`) além de excluir cargos seniores
- Evitar a perda de dados antigos usando atualização por URL da vaga (upsert)
- Agendar a coleta automática com GitHub Actions
- Adicionar testes para as regras de filtro
