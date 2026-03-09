# Tratamento de erros


try:
  numero = int(input('Digite um número:'))

  resultado=10/numero
  print('Ocorreu um erro')
except ZeroDivisionError:
  print('Não é possível dividir por ZERO')
  
except ValueError:
  print('Digite somente número')
  
else:
  print(f'Resultado: {resultado}')
  
