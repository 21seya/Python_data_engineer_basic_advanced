try:
     gols = int(input("Quantos gols o Brasil fez ?: "))
     jogos = int(input("Em Quantos jogos: "))

     media: float = gols / jogos

     print(f"A media de gols por jogo: {media}") 

except ValueError:
     print("Você precisa digitar números inteiros. ")

except ZeroDivisionError:
     print("A quantidade de jogos não pode ser zero. ")
