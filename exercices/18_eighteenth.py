from math import sin, cos, tan, radians


angulo = float(input("Digite o valor do Angulo em Graus: "))

print(f"usando o angulo {angulo} como base temos o seno {sin(radians(angulo)):.4f} o cosseno {cos(radians(angulo)):.4f} e a tangente {tan(radians(angulo)):.4f}.")
