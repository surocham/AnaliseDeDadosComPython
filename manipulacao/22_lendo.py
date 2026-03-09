arquivo = 'manipulacao/alunas.txt'
alunas = []
# with open(arquivo, mode='w', encoding='utf-8') as lista:
#   lista.write('Ana\n')
#   lista.write('Beatriz\n')
#   lista.write('Gisele\n')
  
# with open(arquivo, mode='r', encoding='utf-8') as lista:
#     conteudo = lista.read()
    
with open(arquivo, mode='r', encoding='utf-8') as lista:
    for linha in lista:
# O strip ele remove as quebras e espaços
      print(linha.strip())
      
with open(arquivo, mode='r', encoding='utf-8') as lista:
  for linhas in lista.readlines():
    alunas.append(linha.strip())
    
  
print(alunas)      