# As Organizações Tabajara resolveram dar um aumento de salário aos seus colaboradores e lhe contrataram para desenvolver o programa que calculará os reajustes. Faça um programa que recebe o salário de um colaborador e o reajuste segundo o seguinte critério,baseado no salário atual:
# - salários até R$ 1280,00 (incluindo) : aumento de 20%
# - salários entre R$ 1280,00 e R$ 2700,00 : aumento de 15%
# - salários entre R$ 2700,00 e R$ 3500,00 : aumento de 10%
# - salários de R$ 3500,00 em diante : aumento de 5%
# Após o aumento ser calculado, informe na tela: o nome do funcionário, assim como o valor do aumento e o novo salário.

# Entrada dos dados
nome = input('Informe o Nome do Funcionário: ')
salario = float(input('Informe o Salário do Funcionário: '))

# Processamento dos dados
if salario <= 1280:
    percentual = 0.20
elif salario > 1280 and salario <= 2700:
    percentual = 0.15
elif salario > 2700 and salario <= 3500:
    percentual = 0.10
else:
    percentual = 0.05

# Saída dos dados
print(f'Sr(a) {nome} o seu aumento será de R$ {salario * percentual}, com isso o seu novo salário será de R$ {salario + salario * percentual}')
