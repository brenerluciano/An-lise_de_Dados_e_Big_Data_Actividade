numeros = []

for i in range(10):
    while True:  # fica pedindo até o usuário digitar um inteiro válido
        try:
            num = int(input(f"Digite o {i+1}º número inteiro: "))
            numeros.append(num)
            break
        except ValueError:
            print("⚠️ Entrada inválida! Digite apenas números inteiros.")

print("\n📌 Lista de números digitados:", numeros)

# Solicitar novo número para busca
while True:
    try:
        novo_num = int(input("\nDigite um número para buscar na lista: "))
        break
    except ValueError:
        print("⚠️ Entrada inválida! Digite apenas números inteiros.")

# Buscar posições
posicoes = [i for i, valor in enumerate(numeros) if valor == novo_num]

if posicoes:
    print(f"\n✅ O número {novo_num} foi encontrado nas posições: {posicoes}")
else:
    print(f"\n❌ O número {novo_num} não foi encontrado na lista.")
