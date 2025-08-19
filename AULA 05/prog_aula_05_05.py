# Faça um programa que receba do usuário o nome e a idade de 10 pessoas. Ao final mostre a soma e a média das idades.

# Processamento de Dados
soma = 0
for i in range(2):
  nome = input("Informe seu Nome: ")
  idade = int(input("Informe sua idade: "))
  soma = soma + idade
 


 # Saída dos dados
media = soma / (i+1)
print(f'A Soma das idades foi : {soma} anos.')
print(f'A Média das idades foi: {media:.1f} anos.')

 