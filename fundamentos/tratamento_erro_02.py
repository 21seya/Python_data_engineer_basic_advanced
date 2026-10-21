try:
    gols = int(input("Quantos gols o Brasil fez ?: "))

    if gols >= 3:
        print("O brasil fez muitos gols. ")
    elif gols >= 1 or gols == 2:
        print("O brasil marcou , porém poderia ter feito mais.")
    else:
        print("O brasil não marcou gols. ")       
except ValueError:
    print("Por favor digitar somente números inteiros.")