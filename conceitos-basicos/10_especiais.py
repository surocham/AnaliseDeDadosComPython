# Operações especiais

# Exemplos de operadores
# += Incremento
# -= Decremento
# % Resto

valorA = int(input('Qual o valor A?'))
valorB = int(input('Qual o valor B?'))

valorA += 5
valorB -= 2

print('Valor final A: ', valorA)
print('Valor final B: ', valorB)

if valorA % 2 == 0:
    print('Número par')
else:
  print('Número impar')