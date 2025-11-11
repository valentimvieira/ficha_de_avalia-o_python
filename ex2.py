print("[a]")
print("[b]")

opcao = input("Escolha uma letra : ")

match opcao :
    case "a":
        letra = "A"
    case "b":
        letra = "B"
    case _:
        letra = "invalida"



print("A letra que escolheu foi {}"  .format(letra))