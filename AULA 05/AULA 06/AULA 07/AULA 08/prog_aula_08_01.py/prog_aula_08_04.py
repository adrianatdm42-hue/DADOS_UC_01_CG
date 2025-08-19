# - Foi realizada uma pesquisa de algumas características físicas da população de uma certa região, a qual coletaram os seguintes dados referentes a cada habitante para serem analisados:
# sexo (masculino e feminino)
# cor dos olhos (azuis, verdes ou castanhos)
# cor dos cabelos (louros, castanhos, pretos)
# idade
#Faça um programa que determine e escreva:
# a maior idade dos habitantes;
# a quantidade de indivíduos do sexo feminino cuja idade está entre 18 e 35 anos, inclusive;
# a quantidade de indivíduos que tenham olhos verdes e cabelos louros.

# Entrada de dados
maior_idade = 0
mulheres_18_35 = 0
olhos_verdes_cabelos_louros = 0

print("Pesquisa de características físicas\n")

while True:
    try:
        idade = int(input("Idade: "))
        if idade > maior_idade:
            maior_idade = idade

        sexo = input("Sexo (M/F): ").strip().upper()
        olhos = input("Cor dos olhos (AZUIS/VERDES/CASTANHOS): ").strip().upper()
        cabelos = input("Cor dos cabelos (LOUROS/CASTANHOS/PRETOS): ").strip().upper()

        #  Mulheres entre 18 e 35 anos
        if sexo == 'F' and 18 <= idade <= 35:
            mulheres_18_35 += 1

        #  Pessoas com olhos verdes e cabelos louros
        if olhos == 'VERDES' and cabelos == 'LOUROS':
            olhos_verdes_cabelos_louros += 1

        # Pergunta se deseja continuar
        continuar = input("Deseja adicionar outra pessoa? (S/N): ").strip().upper()
        if continuar != 'S':
            break

    except ValueError:
        print("Entrada inválida. Tente novamente.")

# Resultados
print("\n--- Resultados da Pesquisa ---")
print(f"a) Maior idade dos habitantes: {maior_idade}")
print(f"b) Mulheres com idade entre 18 e 35 anos: {mulheres_18_35}")
print(f"c) Pessoas com olhos verdes e cabelos louros: {olhos_verdes_cabelos_louros}")

