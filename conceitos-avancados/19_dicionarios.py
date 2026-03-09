# Dicionários em Python
"""
Dicionários é uma estrutura que organiza
dados em chave e valor.
"""
aluna = {
  'nome':'Ana',
  'idade':'45',
  'curso':'Python',
  'status':True
}

print(aluna['nome'])

# atualizar a idade (sobrescreve)
aluna['idade'] = 54

print(aluna)

############################
# Dicionários e listas

# Dicionário usamos quando queremos representar uma única coisa que tem várias informações.
# Lista usamos quando queremos gravar vários valores das mesmas coisas.

escola = [
  {
    "nome":"Ana",
    "idade":"45",
    "curso":"Python",
    "status":True
  },
  {
    "nome":"Cynthia",
    "idade":34,
    "curso":"C#",
    "status":True
  },
  {
    "nome":"Clarice",
    "idade":"23",
    "curso":"Dados",
    "status":False
  }
]

# print(escola)

for aluna in escola:
#   print(aluna)

# F string é uma forma de escrever variaveis
#dentro do texto
  print(f'Nome: {aluna['nome']}')
  print(f'Curso: {aluna['curso']}')
  print('-' * 20)