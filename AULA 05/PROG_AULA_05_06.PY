# Utilizando a estrutura do programa anterior, identifique a idade da pessoa mais velha.

# Processamento de Dados
soma = 0
maior = 0
for i in range(2):
  nome = input("Informe seu Nome: ")
  idade = int(input("Informe sua idade: "))
  if idade > maior:
    maior = idade
  soma = soma + idade
  
 # Saída dos dados
media = soma / (i+1)
print(f'A Soma das idades foi : {soma} anos.')
print(f'A Média das idades foi: {media:.1f} anos.')
print(f"A idade da pessoa mais velha é {maior} anos.")

