def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    resultado = 0
    negativo = False

    # Verifica se o resultado será negativo para fazer os cálculos corretamente.
    if a < 0 and b >= 0:
        a = -a
        negativo = True
    elif b < 0 and a >= 0:
        b = -b
        negativo = True
    elif a < 0 and b < 0:
        a = -a
        b = -b

    for _ in range(b):
        resultado = soma(resultado, a)

    if negativo:
        resultado = -resultado

    return resultado


def potencia(a, b):
    resultado = 1
    for _ in range(b):
        resultado = multiplicacao(resultado, a)
    return resultado


# Programa principal
while True:
    print("\n=== Calculadora com sub-rotinas ===")
    a = int(input("Digite o primeiro número: "))
    b = int(input("Digite o segundo número: "))

    print("\nEscolha a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Potência")

    opcao = int(input("Opção: "))

    if opcao == 1:
        print(f"\nResultado da soma: {soma(a, b)}")
    elif opcao == 2:
        print(f"\nResultado da subtração: {subtracao(a, b)}")
    elif opcao == 3:
        print(f"\nResultado da multiplicação: {multiplicacao(a, b)}")
    elif opcao == 4:
        print(f"\nResultado da potência: {potencia(a, b)}")
    else:
        print("\nOpção inválida!")

    repetir = input("\nDeseja realizar um novo cálculo? (S/N): ").strip().upper()
    if repetir != 'S':
        print("\nPrograma encerrado!")
        break
