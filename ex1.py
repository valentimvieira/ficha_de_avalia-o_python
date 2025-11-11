
print("[1] Segunda-feira")
print("[2] Terça-feira ")
print("[3] Quarta-feira ")
print("[4] Quinta-feira ")
print("[5] Sexta-feira ")
print("[6] Sabado")
print("[7] Domingo")

opcao = int(input("escolha um dia da semana : "))

match opcao :
    case 1:
        dia = "Segunda-feira"
    case 2:
        dia = "Terça-feira"
    case 3:
        dia = "Quarta-feira"
    case 4:
        dia = "Quinta-feira"
    case 5:
        dia = "Sexta-feira"
    case 6:
        dia = "Sabado"    
    case 7:
        dia = "Domingo"



print("O dia da semana é {}" .format(dia))