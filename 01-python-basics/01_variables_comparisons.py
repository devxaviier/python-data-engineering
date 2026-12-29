# Parte 1: comparações
preco = 3200
categoria = "Web"

print(preco > 3200)
print(preco >= 3200)
print(categoria == "Dados")

# Parte 2: análise de uma venda

#declaração das variáveis da venda
cidade = "Manaus"
valor = 1500
desconto = 0.1
pago = True

#Ruim: repete o código
#confere o tipo de cada dado da venda
print(type(cidade))
print(type(valor))
print(type(desconto))
print(type(pago))

#calcula o valor da venda já com o desconto aplicado
valor_final = valor - (valor * desconto)
print("O valor final da venda é:", valor_final)

# Verifica se passa de 3200 e se é de Manaus com pelo menos 3000
print(valor_final > 3200)

print(cidade == "Manaus" and valor_final >= 3000)