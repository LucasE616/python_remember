# FOR = Loop que percorre sequências, repetindo ações PARA cada item
# WHILE = Loop que repete ações ENQUANTO uma condição for verdadeira

# Exemplo com FOR
print('Exemplo com FOR')
boletim01 = []

for x in range(3):
   aluno = input('Aluno: ')
   nota = float(input('Nota: '))
   resultado = [aluno, nota]
   boletim01.append(resultado)

print(f'Boletim 01: {boletim01}')

for n in boletim01:
   aluno = n[0]
   nota = n[1]
   print(f'B1 - O aluno {aluno} tirou nota {nota}')


# Exemplo com WHILE
print('Exemplo com WHILE')
boletim02 = []

contador = 1
while contador <= 3:
   aluno = input('Aluno: ')
   nota = float(input('Nota: '))
   resultado = [aluno, nota]
   boletim02.append(resultado)

   contador += 1

print(f'Boletim 02: {boletim02}')

for n in boletim02:
   aluno = n[0]
   nota = n[1]
   print(f'B2 - O aluno {aluno} tirou nota {nota}')