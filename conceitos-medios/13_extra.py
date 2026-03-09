# Condições com if, else e elif em Python

nota1 = 7
nota2 = 8
nota3 = 5

media = (nota1+nota2+nota3) / 3

if media >= 7:
  print('Aprovada', round(media, 2))
elif media >= 5:
  print('Recuperação', round(media, 2))
else:
  print('Reprovada!',round(media, 2))