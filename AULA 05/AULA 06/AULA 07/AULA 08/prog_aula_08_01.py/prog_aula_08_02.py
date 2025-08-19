#O Departamento Estadual de Meteorologia solicitou o desenvolvimento de um programa que leia um conjunto indeterminado de temperaturas, ao final informe a menor e a maior temperatura, bem como a média dela.

# Lista para armazenar as temperaturas
temperaturas = []

print("Digite as temperaturas (digite 'sair' para encerrar): ")

while True:
    entrada = input("Temperatura: ")

    if entrada.lower() == 'sair':
        break

    try:
        temp = float(entrada)
        temperaturas.append(temp)
    except ValueError:
        print("Por favor, digite um número válido ou 'sair' para encerrar.")

# Verifica se a lista não está vazia
if temperaturas:
    menor = min(temperaturas)
    maior = max(temperaturas)
    media = sum(temperaturas) / len(temperaturas)

    print("\n--- Resultados ---")
    print(f"Menor temperatura : {menor:.2f}°C")
    print(f"Maior temperatura : {maior:.2f}°C")
    print(f"Média das temperaturas : {media:.2f}°C")
else:
    print("Nenhuma temperatura foi informada.")
