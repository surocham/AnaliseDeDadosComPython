# Condições com if, else e elif em Python

idade = 65
e_membro = True

if idade >= 60:
  if e_membro:
    print('30% de desconto')
  else:
    print('20% de desconto')
elif idade >= 50:
  print('Vale compras com cashback')
else:
  print('Sem desconto')