numeros = []

print("Digite 10 números inteiros abaixo.")
for i in range(10):
    while True:  # pede entrada até o usuário digitar um inteiro válido
        try:
            num = int(input(f"Digite o {i+1}º número inteiro: "))
            numeros.append(num)
            break
        except ValueError:
            print("⚠️ Entrada inválida! Digite apenas números inteiros.")

print("\n📌 Lista dos números que você digitou:", numeros)

teve_negativo = False

for i in range(len(numeros)):
    # Aqui olho se o número na posição i é menor que zero
    if numeros[i] < 0:
        # Se sim troco o valor naquela posição por 0
        numeros[i] = 0
        teve_negativo = True

if teve_negativo:
    print("\n✅ Lista com valores negativos já trocados por 0:")
    print(numeros)
else:
    print("\nℹ️ Nenhum número negativo foi digitado.")

