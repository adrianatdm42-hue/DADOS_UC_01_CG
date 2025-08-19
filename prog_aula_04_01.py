#Faça um Programa que pergunte em que turno você estuda. Peça para digitar: M - Matutino ou V - Vespertino ou N - Noturno. Imprima a mensagem "Bom Dia!", "Boa Tarde!" ou "Boa Noite!" ou "Valor Inválido!", conforme o caso.
#Em qual turno você estuda?

# Entrada dos dados
Nome = input ("Informe seu nome: ")
turno = input("Informe M - Matutino ou V - Vesprtino ou N - Noturno para seu turno: ")
# Saída dos dados
if turno == "M" or turno == "m":
    print (f" Sr(a) {Nome}, Bom dia!")
elif turno == "V" or turno == "v" :
    print (f" Sr(a) {Nome}, Boa tarde!")
elif turno =="N" or turno == "n":
    print (f" Sr(a) {Nome}, Boa noite!")
else:
    print ("Dados do turno incorretos!")


