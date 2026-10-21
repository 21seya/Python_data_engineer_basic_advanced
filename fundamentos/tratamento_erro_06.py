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

    if gols == 0:
        print("O Brasil não marcou nesse jogo.")
    elif gols == 1:
        print("O Brasil marcou 1 gol nesse jogo.")
    else:
        print(f"O Brasil marcou {gols} gols nesse jogo.")

print(f"Total de gols do Brasil: {total_gols}")

media = total_gols / 3

print(f"Média de gols por jogo: {media}")
