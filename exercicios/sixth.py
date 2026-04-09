# nota1 = float(input('primeira nota :'))

# nota2 = float(input('segunda nota :'))


# media = (nota1 + nota2) / 2

# print(f"a primeira nota é {nota1} e a segunda é {nota2}, então sua media é {media:.2f}")

contador = 1

soma = 0

while True:

    nota = float(input(f"Digite a {contador}° nota: "))
    contador+=1
    soma += nota


    if contador > 2:
        resposta = str(input("Deseja adicionar outra nota ? (S/N)").upper())
        if resposta == 'N':
            print(f"A media das {contador -1} notas é {soma / (contador -1):.2f}")
            break