# Importamos esse modulo porque conseguimos interagir com o sistema operacional

import os

arquivo = 'manipulacao/alunas.txt'
alunas = []

if os.path.exists(arquivo):
  os.remove(arquivo)
  print('Arquivo removido!')
else:
  print('Arquivo não encontrado')