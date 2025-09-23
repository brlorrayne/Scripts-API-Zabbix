"""

Author: Lorrayne Rodrigues Batista
Contato: https://www.linkedin.com/in/brlorrayne/

Bibliotecas:

1 - requests: faz requisições HTTP para a API do Zabbix.
2 - json: converte dados Python ↔ JSON.
3 - pandas: manipula dados em tabelas (DataFrame) e exporta Excel.
4 - os: lida com arquivos e caminhos no sistema operacional.
5 - time: trabalhar com timestamps e calcular datas passadas.

Resumo do script:

1 - Conecta no Zabbix usando usuário e senha.
2 - Busca todos os incidentes da última semana.
3 - Organiza os dados e salva em um arquivo Excel.
4 - Mostra o caminho do arquivo gerado.

Executado: Via VS CODE

"""


import requests
import json
import pandas as pd
import os
import time

# Autenticação
def zabbix_auth(url, username, password):
    payload = {
        "jsonrpc": "2.0",
        "method": "user.login",
        "params": {
            "username": username,
            "password": password
        },
        "id": 1
    }
    headers = {"Content-Type": "application/json"}
    response = requests.post(url, headers=headers, data=json.dumps(payload))
    data = response.json()
    if "result" in data:
        return data["result"]
    else:
        raise Exception(f"Erro de autenticação: {data.get('error')}")

# Buscar incidentes da última semana
def get_incidents_last_week(url, token, limit=1000):
    # Timestamp da data de 7 dias atrás
    time_from = int(time.time()) - 7*24*60*60

    payload = {
        "jsonrpc": "2.0",
        "method": "problem.get",
        "params": {
            "output": [
                "eventid",
                "r_eventid",
                "clock",
                "r_clock",
                "name",
                "acknowledged",
                "severity",
                "opdata",
                "suppressed",
                "urls"
            ],
            "sortfield": "eventid",
            "sortorder": "DESC",
            "time_from": time_from,
            "limit": limit
        },
        "id": 2
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}"
    }

    response = requests.post(url, headers=headers, data=json.dumps(payload))
    data = response.json()
    if "result" in data:
        return data["result"]
    else:
        raise Exception(f"Erro ao buscar incidentes: {data.get('error')}")

# Exportar para Excel
def export_to_excel(incidents, filename="incidentes_ultima_semana.xlsx"):
    lista = []
    for inc in incidents:
        ack = "Sim" if inc.get("acknowledged") == "1" else "Não"
        lista.append({
            "EventID": inc.get("eventid"),
            "Problema": inc.get("name", ""),
            "Aberto_em": pd.to_datetime(int(inc.get("clock", 0)), unit='s'),
            "Fechado_em": pd.to_datetime(int(inc.get("r_clock", 0)), unit='s') if inc.get("r_clock") else "",
            "Severidade": inc.get("severity", ""),
            "Reconhecido": ack,
            "Dados Operacionais": inc.get("opdata", ""),
            "Suprimido": inc.get("suppressed", ""),
            "URLs": ", ".join(inc.get("urls", [])) if inc.get("urls") else ""
        })
    df = pd.DataFrame(lista)
    df.to_excel(filename, index=False)

    caminho_completo = os.path.abspath(filename)
    print(f"✅ Arquivo gerado em: {caminho_completo}")

# Main
if __name__ == "__main__":
    zabbix_url = "http://1.1.1.1/zabbix/api_jsonrpc.php" # Adicione o IP do seu servidor Zabbix.
    username = "Admin" # Adicione seu usuário Zabbix.
    password = "zabbix" # Adicione sua senha Zabbix.

    try:
        token = zabbix_auth(zabbix_url, username, password)
        incidents = get_incidents_last_week(zabbix_url, token, limit=1000)
        export_to_excel(incidents, "incidentes_ultima_semana.xlsx")
    except Exception as e:
        print("❌ Erro:", e)