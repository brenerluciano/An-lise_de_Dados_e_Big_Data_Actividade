numeros_sorteados = []
numeros_jogados_cartao = []
qtd_pontos = 0

print("Abaixo digite o 6 números sorteados da Mega Sena: ")
for i in range(6):
    while True: 
        try:
            num = int(input(f"Digite o {i+1}º número: "))
            numeros_sorteados.append(num)
            break
        except ValueError:
            print("⚠️ Entrada inválida! Digite apenas números inteiros.")

print("\nAgora, abaixo digite os 6 números do cartão que você jogou: ")
for i in range(6):
    while True: 
        try:
            num = int(input(f"Digite o {i+1}º número: "))
            numeros_jogados_cartao.append(num)
            break
        except ValueError:
            print("⚠️ Entrada inválida! Digite apenas números inteiros.")

print("\n📌 Lista dos números sorteados na Mega Sena:", numeros_sorteados)
print("\n📌 Lista dos números que você jogou:", numeros_jogados_cartao)


for numero_jogado in numeros_jogados_cartao:

    if numero_jogado in numeros_sorteados:
        
        qtd_pontos = qtd_pontos + 1 

if qtd_pontos > 0:
    print("\nA quantidade de pontos que você fez foi: ")
    print(qtd_pontos)
else:
    print("\nVocê não fez nenhum ponto")

