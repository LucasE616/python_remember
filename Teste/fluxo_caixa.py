fluxo_caixa = []

print("Bem-vindo ao sistema de fluxo de caixa!")

def dados_fluxo(tipo='entrada'):
   descricao = input('Descrição: ')
   valor = input('Valor: R$ ')
   valor = valor.replace(',', '.')  # Substitui vírgula por ponto, se necessário
   valor = float(valor)

   if tipo == 'saida':
      valor = -abs(valor)  # Garante que o valor seja negativo para saídas

   fluxo_caixa.append({
      'descricao': descricao,
      'valor': valor
   })

while True:
   print('1 - Adicionar entrada')
   print('2 - Adicionar saída')
   print('3 - Sair')

   opcao = int(input('Escolha uma opção: '))

   if opcao == 1:
      print('Insira a descrição e o valor de entrada...')
      dados_fluxo('entrada')
   elif opcao == 2:
      print('Insira a descrição e o valor de saída...')
      dados_fluxo('saida')
   else:
      break

# Nota Fiscal
total = 0
for item in fluxo_caixa:
   print(f"Decrição: {item['descricao']}, Valor: R${item['valor']:.2f}")
   total += item['valor']

print(f'Total do fluxo de caixa: R${total:.2f}')
