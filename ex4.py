print("-------Menu--------- ")
print("[1] Viagem para Paris ")
print("[2] Viagem para Paris/alogamento ")
print("[3] Viagem para Paris/alogamento/alimentaçao ")
print("[4] Viagem para Paris/alogamento/Museus ")
opcao = float(input("Escolha uma opção "))
Custo_da_viagem = 100


match opcao :
    case 1:
        custo_total_da_viagem = Custo_da_viagem + (Custo_da_viagem*0)
    case 2:
        custo_total_da_viagem = Custo_da_viagem + (Custo_da_viagem*1)
    case 3:
        custo_total_da_viagem = Custo_da_viagem + (Custo_da_viagem*3)
    case 4:
        custo_total_da_viagem = Custo_da_viagem + (Custo_da_viagem*4)
    


print("O valor da viagem é {}" .format(custo_total_da_viagem))