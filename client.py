import requests

# URL da sua API
url = "http://127.0.0.1:8000/prever"

# Dados que vamos enviar
dados = {
    "categoria": "infra",
    "tempo": 9
}

# Faz requisição POST
response = requests.post(url, json=dados)

# Mostra resposta
print("Status:", response.status_code)
print("Resposta:", response.json())