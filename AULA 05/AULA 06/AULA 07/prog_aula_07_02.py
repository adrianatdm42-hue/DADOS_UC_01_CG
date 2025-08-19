# Criando um programa para armazenar em uma lista o nome e a idade de 5 pessoas.

# Coletando os dados
nomes = []
idades = []
for i in range(5):
    nomes.append(input('Informe o Nome: '))
    idades.append(int(input('Informe a Idade: ')))
print('LISTAGEM DOS USUÁRIOS')
for i in range(5):
    print(f'{nomes[i]} - {idades[i]}')