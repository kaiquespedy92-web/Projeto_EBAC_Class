nome = input("Digite o seu nome: ")
print("Olá", nome, "seja bem vindo a calculadora inteligente")
lucro_celulares = float(input("Digite o lucro de celulares: "))
print(f"R${lucro_celulares:.2f}")
lucro_notebooks = float(input("Digite o lucro de notebooks: "))
print(f"R${lucro_notebooks:.2f}")

#adição
comissão = (lucro_celulares + lucro_notebooks)* 0.020979
print(f"Comissão de R${comissão:.2f}")
lucro_total = (lucro_celulares + lucro_notebooks) - comissão
print(lucro_total)
target = float(input("Digite o target de lucro: "))
print(f"R${target:.2f}")
target_vs_real = lucro_total / target
print(f"{target_vs_real:.2%}")
if target_vs_real == 1:
    print("Meta atingida!")
else:
    print("Meta não atingida!")
dif = 1 - target_vs_real
print(f"Gap de {dif:.2%}")
for target_atual in range(0, 101, 10):
    print(f"{target_atual/100:.2%}")
    if target_atual == target_vs_real:
        break