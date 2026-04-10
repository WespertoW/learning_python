# import math (Importa toda as funções do modulo) e precisa declarar o modulo antes da função ex: math.sqrt(num)
from math import sqrt, floor # importa apenas o que vai usar e não precisa declarar ex: sqrt(num)
import random

num = int(input("digite um numero: "))

raiz = sqrt(num)

print(f" A raiz de {num} é = {raiz:.3f}")

print(f" A raiz arredondado ^ de {num} é = {floor(raiz):.3f}")

num_random = random.randint(1,50)

print (f"numero aleatorio: {num_random}")