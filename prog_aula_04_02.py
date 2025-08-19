# Faça um Programa que peça um número correspondente a um determinado ano e em seguida informe se este ano é ou não bissexto.

#Entrada de dados
ano = int(input("Informe um ano qualquer: "))

#Saída de dados 
if ano % 4 == 0:
    print(f"O Ano de {ano} é Bissexto.")
else:
    print(f"O Ano de {ano} não é Bissexto.")