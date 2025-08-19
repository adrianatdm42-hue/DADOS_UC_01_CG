# Crie um programa que solicite ao usuário dez números inteiros e os armazene em uma lista. Depois exiba a lista completa, assim como o maior e o menor número da lista. Também mostre a soma e a média de todos os números.

# Lista para armazenar os números
numeros = []

# Coleta de 10 números inteiros
for i in range(5):
    while True:
        try:
            num = int(input(f"Digite o {i + 1}º número inteiro: "))
            numeros.append(num)
            break
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")

# Exibindo os resultados
print("\n--- Resultados ---")
print(f"Números digitados: {numeros}")
print(f"Maior número: {max(numeros)}")
print(f"Menor número: {min(numeros)}")
print(f"Soma dos números: {sum(numeros)}")
print(f"Média dos números: {sum(numeros) / len(numeros):.2f}")

