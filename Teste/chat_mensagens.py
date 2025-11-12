import os

mensagens = []

nome = input('Nome: ')

while True:
   # limpa o terminal
   os.system('cls')

   if len(mensagens) > 0:
      for m in mensagens:
         print(f'{m['nome']} - {m['texto']}')

   print('--------------------')

   # Obtendo texto
   texto = input('Mensagem: ')
   if texto.upper() == 'FIM':
      break

   # Adicionando mensagem na lista
   mensagens.append({
      'nome': nome,
      'texto': texto
   })