numero_valido = False

while numero_valido == False:
    try:
        gols = int(input("Quantos gols o Brasil fez? "))

        numero_valido = True

    except ValueError:
        print("Valor inválido. Digite um número inteiro.")

print(f"O Brasil fez {gols} gols.")