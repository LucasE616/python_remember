salario = float(input("Digite seu salário: "))

if salario <= 3000:
   print(f'Programador Júnior - Salário: R$ {salario}')
elif salario > 3000:
   print(f'Programador Pleno - Salário: R$ {salario}')
elif salario > 6000 and salario <=15000:
   print(f'Programador Sênior - Salário: R$ {salario}')
else:
   print(f'Tech Lead - Salário: R$ {salario}')
