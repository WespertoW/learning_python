
alunos=[]
notas=[]
materias=[]
for i in range(1,5):
    alunos.append(str(input(f"\n\nDigite o nome do {i}° aluno: ")))
    notas.append(float(input(f"Digite o valor da nota: ")))
    materias.append(str(input(f"Digite o nome da materia desta nota: ")))

for i, (aluno, nota, materia) in enumerate(zip(alunos, notas, materias), 1):
    print(f"\n\nO {i}° Aluno é {aluno} e ele tirou {nota} em {materia}")