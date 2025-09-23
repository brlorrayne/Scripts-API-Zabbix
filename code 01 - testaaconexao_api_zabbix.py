"""

Author: Lorrayne Rodrigues Batista
Contato: https://www.linkedin.com/in/brlorrayne/

Bibliotecas:

1 - requests: faz requisições HTTP para a API do Zabbix.
2 - json: converte dados Python ↔ JSON.
    
Resumo do script:

Esse script testa a conexão e autenticação na API do Zabbix, retornando se o login foi aceito (token de autenticação) ou recusado (erro).

1 - Importa bibliotecas necessárias
2 - Define variáveis principais
3 - Cria o payload (corpo da requisição)
4 - Define os headers
5 - Envia a requisição POST
6 - Exibe a resposta

Executado: Via VS CODE

"""

import requests
import json

zabbix_url = 'http://1.1.1.1/zabbix/api_jsonrpc.php' # Adicione o IP do seu servidor Zabbix.
username = 'Admin'  # Adicione seu usuário Zabbix.
password = 'zabbix' # Adicione sua senha Zabbix.

payload = {
    "jsonrpc": "2.0",
    "method": "user.login",
    "params": {
        "username": username,
        "password": password
    },
    "id": 1
}

headers = {
    "Content-Type": "application/json"
}

response = requests.post(zabbix_url, headers=headers, data=json.dumps(payload))

print("Status Code:", response.status_code)
print("Resposta da API:", response.text)