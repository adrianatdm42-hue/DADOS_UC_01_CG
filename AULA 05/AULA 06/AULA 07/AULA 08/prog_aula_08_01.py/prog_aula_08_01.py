# Faça um programa que solicite o salário bruto de um funcionário para calcular o seu salário líquido, sabendo que são descontados 11% para o Imposto de Renda, 8% para o INSS e 5% para o sindicato.

# Entrada dos dados
nome = input('Informe o Nome do Funcionário: ')
salario_bruto = float(input('Informe o Salário do Funcionário: R$ '))
ir = salario_bruto * 0.11
inss = salario_bruto * 0.08
sindicato = salario_bruto * 0.05

salario_liquido = salario_bruto - ir - inss - sindicato

# Processamento dos dados
print("\nResumo do salário:")
print(f"Salário Bruto      : R$ {salario_bruto:.2f}")
print(f"Desconto IR (11%)  : R$ {ir:.2f}")
print(f"Desconto INSS (8%) : R$ {inss:.2f}")
print(f"Desconto Sindicato : R$ {sindicato:.2f}")
print(f"Salário Líquido    : R$ {salario_liquido:.2f}")



