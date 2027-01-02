import requests

# Extrair dados da API Open-Meteo para previsão do tempo
url = "https://api.open-meteo.com/v1/forecast"

# Manaus: temperatura máxima diária para os próximos 7 dias
# Parâmetros da requisição
parametros = {
    "latitude": -3.119,
    "longitude": -60.022,
    "daily": "temperature_2m_max",
    "forecast_days": 7,
    "timezone": "auto",
}

# Faz o pedido, esperando no máximo 30 segundos por uma resposta
resposta = requests.get(url, params=parametros, timeout=30)
# Interrompe o programa se a API devolver um erro HTTP
resposta.raise_for_status()
# Converte a resposta JSON em um dicionário Python
dados = resposta.json()

# Mostra os dados extraídos
print(dados["daily"])
# Mostra o número de dias de previsão
print(len(dados["daily"]["time"]))
# Mostra a maior temperatura máxima prevista para os próximos 7 dias
print(max(dados["daily"]["temperature_2m_max"]))