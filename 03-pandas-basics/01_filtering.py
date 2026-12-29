import pandas as pd

vendas = pd.DataFrame({
    "id": [1, 2, 3, 4, 5, 6, 7, 8],
    "cidade": ["Manaus", "Brasília", "Manaus", "Brasília",
               "Recife", "Manaus", "Brasília", "Recife"],
    "valor": [5000, 2000, 4000, 8000, 1500, 3500, 3200, 4500]
})

# Tabela completa
print(vendas)

# Filtra as vendas de Manaus
print(vendas[vendas["cidade"] == "Manaus"])