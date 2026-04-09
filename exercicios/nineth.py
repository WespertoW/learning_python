numero = int(input("digite um numero: "))

linhas_tabuada = "\n" .join([f"{numero} x {x:2} = {numero * x:2}"for x in range(1, 11)])

print(f"""

{"="*30}
{"Tabuada Multiplicação":^30}
{linhas_tabuada}
{"="*30}
""")
