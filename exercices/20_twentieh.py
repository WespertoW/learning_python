from random import shuffle #choice


alunos = []

for i in range(1,5):
    alunos.append(str(input(f"Digite o nome do {i}° Aluno: ")))

shuffle(alunos)

for i, aluno in enumerate(alunos,1):
    print(f"O {i}° Aluno a Se apresentar é o aluno {aluno}")


#A opção abaixo em grandes listas seria ruim pois usaria muita memoria pra excluir cada objeto na lista.

# for i in range(1,5):
#     aluno = choice(alunos)
#     print(f"O {i}° aluno a se apresentar é {aluno}")
#     alunos.remove(aluno)