from math import sqrt


altura = float(input("Digite a Altura: "))
Largura = float(input("Digite a Largura: ")) 


print(f"A hipotenusa do triangulo de area {altura * Largura / 2:.2f} é {sqrt((pow(altura, 2)) + (pow(Largura, 2)))}")