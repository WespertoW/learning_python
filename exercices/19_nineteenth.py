#faça uma estrutura de repetição pra ler os nomes dos alunos, guarde os valores em uma tupla e importe o modulo aleatorio para decidir o aluno usando a posição do aluno na lista.
from random import choice


alunos = []

for i in range(1,5):
    alunos.append(str(input(f"digite o nome do {i}° Aluno: ")))


print(f"o Aluno escolhido para apagar o quado é {choice(alunos)}")