dias_alugado = float(input("Quantos dias o Carro foi Alugado? "))

km_rodado = float(input(f" Quantos KM Rodados nesses {dias_alugado:.0f} Dias? "))

print(f"o Total a pagar por {dias_alugado:.0f} Dias Alugados e {km_rodado} Km rodados é {(dias_alugado * 60)+(km_rodado * 0.15):.2f}")