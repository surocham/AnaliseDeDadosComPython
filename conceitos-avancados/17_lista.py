# Listas em Python

cursos = ['Python', 'Git', 'Design', 'CV']

# Imprimindo a lista e o indice 1
print(cursos)
print(cursos[1])

# Alterando o indice 1
cursos[1] = 'Git e GitHub'
print(cursos)

# Adicionando um valor
cursos.append('Dados')
print(cursos)

# Removendo 2 cursos
cursos.remove('Design')
cursos.pop(0)
print(cursos)