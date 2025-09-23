"""

Author: Lorrayne Rodrigues Batista
Contato: https://www.linkedin.com/in/brlorrayne/

Bibliotecas:

1 - requests: faz requisições HTTP para a API do Zabbix.
2 - json: converte dados Python ↔ JSON.
3 - pandas: manipula dados em tabelas (DataFrame) e exporta Excel.
4 - os: lida com arquivos e caminhos no sistema operacional.

Resumo do script:

1 - Conecta no Zabbix usando usuário e senha.
2 - Lista todos os templates e seus grupos.
3 - Organiza os dados e salva em um arquivo Excel.
4 - Mostra o caminho do arquivo gerado.

Executado: Via VS CODE

"""

import requests
import json
import pandas as pd
import os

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

# Buscar todos os usuários
def get_users(url, token):
    payload = {
        "jsonrpc": "2.0",
        "method": "user.get",
        "params": {
            "output": ["userid", "username", "name", "surname", "roleid"],
            "selectUsrgrps": ["name"],
            "sortfield": "username"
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
        raise Exception(f"Erro ao buscar usuários: {data.get('error')}")

# Exportar para Excel
def export_to_excel(users, filename="usuarios_zabbix.xlsx"):
    lista = []
    # Mapeamento de roles (roleid) - ajuste conforme roles do seu Zabbix
    roles_map = {
        "1": "Zabbix User",
        "2": "Zabbix Admin",
        "3": "Super Admin"
    }

    for u in users:
        grupos = ", ".join([g["name"] for g in u.get("usrgrps", [])]) if u.get("usrgrps") else "Sem Grupo"
        lista.append({
            "UserID": u.get("userid"),
            "Login": u.get("username"),
            "Nome": f"{u.get('name', '')} {u.get('surname', '')}".strip(),
            "RoleID": u.get("roleid"),
            "Tipo": roles_map.get(str(u.get("roleid")), str(u.get("roleid"))),
            "Grupos": grupos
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
        users = get_users(zabbix_url, token)
        export_to_excel(users, "usuarios_zabbix.xlsx")
    except Exception as e:
        print("❌ Erro:", e)

