# Funções são blocos reutilizáveis de código que executam uma tarefa específica.

def minha_funcao(valor01, valor02):
   return valor01 + valor02

while True:
   print('--- Soma de dois números ---')
   num01 = int(input('Digite o primeiro número: '))
   num02 = int(input('Digite o segundo número: '))

   resposta = minha_funcao(num01, num02)

   print(f'A soma da função é: {resposta}')

   continua = input('Deseja continuar? (s/n): ')
   if continua.lower() != 's':
       break



