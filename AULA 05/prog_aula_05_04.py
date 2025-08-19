# Escreva um programa que, dado 5 números inteiros calcule a soma deles e apresente o resultado ao final.

# Entrada de dados
soma = 0

# Processament de Dados
for i in range(5):
    num = int(input('Informe o Número: '))
    soma = soma + num

    # Saída de Dados
    print(f" O Resultado da Soma é {soma}")