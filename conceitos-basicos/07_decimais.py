# Este é um número FLOAT
preco = 2.50
temperatura = -3.14
media_notas = 7.5

preco_promocional = int(float(input('Valor promocional: ', )))

print('Diferença de valor: ', round(float(preco) - preco_promocional, 2))

# round - arredonda os números
# o 2 ali é a quantidade de casas decimais depois da virgula