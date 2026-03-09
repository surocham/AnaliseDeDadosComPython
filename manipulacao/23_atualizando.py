# Atualizando o arquivo

arquivo = 'manipulacao/alunas.txt'
with open(arquivo, mode='r', encoding='utf-8') as lista:
  alunas = lista.readlines()
  
alunas_atualizadas = []

for aluna in alunas:
  nome = aluna.strip()
  
  if nome != 'Gisele':
    alunas_atualizadas.append(nome)
with open(arquivo, mode='w', encoding='utf-8') as lista:
  for aluna in alunas_atualizadas:
    lista.write(aluna + '\n')