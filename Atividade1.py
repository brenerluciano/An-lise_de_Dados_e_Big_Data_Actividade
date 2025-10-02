#Receba o nome e a nota de 10 alunos e guarde em uma estrutura de dados.
alunos = []  # lista de dicionários: cada item será {"nome": ..., "nota": ...}

for i in range(10):
    nome = input(f"Digite o nome do {i+1}º aluno: ")
    nota = float(input(f"Digite a nota de {nome}: "))
    alunos.append({"nome": nome, "nota": nota})

#Calcule a média das notas recebidas.
soma_notas = sum(aluno["nota"] for aluno in alunos)
media = soma_notas / len(alunos)

#Imprima a média das notas.
print(f"\n Média da turma: {media:.2f}")

#Imprima a maior e a menor nota, bem como quais alunos obtiveram essas notas.
maior_nota = max(aluno["nota"] for aluno in alunos)
menor_nota = min(aluno["nota"] for aluno in alunos)

print(f"\nMaior nota: {maior_nota}")
for aluno in alunos:
    if aluno["nota"] == maior_nota:
        print(f"  {aluno['nome']} tirou {maior_nota}")

print(f"\nMenor nota: {menor_nota}")
for aluno in alunos:
    if aluno["nota"] == menor_nota:
        print(f"  {aluno['nome']} tirou {menor_nota}")

#Imprima alunos com nota abaixo da média.
print("\nAlunos com nota abaixo da média:")
for aluno in alunos:
    if aluno["nota"] < media:
        print(f"{aluno['nome']} - {aluno['nota']}")

#Imprima alunos com nota maior ou igual à média.
print("\nAlunos com nota maior ou igual à média:")
for aluno in alunos:
    if aluno["nota"] >= media:
        print(f"{aluno['nome']} - {aluno['nota']}")
