total_gols = 0

for jogo in range(1, 4):
    numero_valido = False

    while numero_valido == False:
        try:
            gols = int(input(f"Quantos gols o Brasil fez no jogo {jogo}? "))

            numero_valido = True

        except ValueError:
            print("Valor inválido. Digite um número inteiro.")

    total_gols += gols

print(f"Total de gols do Brasil: {total_gols}")
