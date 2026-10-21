try:
    gols = int(input("Quantos gols o Brasil fez ?: "))
    print(gols)
    print(type(gols))
except ValueError:
    print("Você precisa digitar um número inteiro. ")
