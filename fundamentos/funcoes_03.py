def cadastrar_produto(
        nome:str,
        preco:str,
        estoque:int,
)->None:
    print(f"Produto: {nome}")
    print(f"Preço: R${preco:.2f}")
    print(f"Estoque: {estoque} unidades")

cadastrar_produto("Teclado",150.0,20)
print()

#Argumento nomeado
cadastrar_produto(
    nome="Mouse",
    preco=200.00,
    estoque=50
)

#Paramêtro com valores 
def cadastrar_produto(
        nome:str,
        preco:float,
        ativo:bool=True
)->None:
      print(f"Produto: {nome}")
      print(f"Preço: R${preco:.2f}")
      print(f"Ativo: {ativo}")

print()

#cadastrar_produto("Fone de ouvido",300.00)

# *args 
def calcular_total_modo_raiz(
    valor1: float,
    valor2: float,
    valor3: float         
) -> float:
     return valor1 + valor2 + valor3

total = calcular_total_modo_raiz(89.90,200.0,510.0)
print(total)

def calculo_total(*valores:float) -> float:
     print(valores)
     return sum(valores)

total2 = calculo_total(89.90, 200.0, 510.0, 731.21, 922.2)
print(total2)

def mostrar_produtos(*produtos:str) ->None:
     print(produtos)

mostrar_produtos(
     "Teclado",
     "Fone de ouvido",
     "Mouse"
)

def calcular_total_pedido(*valores:float) -> float:
     total = 0
     print(valores)

     for valor in valores:
          total += valor
    
     return total

total3 = calcular_total_pedido(
    120.0,
    89.90,
    45.50,
    199.90,
    491.34
)

print(f"Total do pedido: R${total:.2f}")

def registrar_pedido(
          numero_pedido:int,
          *produtos: str,

)-> None:
     print(f"Pedido #{numero_pedido}")

     for produto in produtos:
          print(f"- {produto}")

#registrar_pedido(
#     1025,
#     "Notebook",
#     "Mouse",
#     "Fone de Ouvido"
#)


#**kwargs 
def cadastrar_clientes(**dados)->None:
     for chave,valor in dados.items():
          print(f"{chave}:{valor}")


cadastrar_clientes(
     nome="wallace",
     email="programdor@outlook.com",
     cidade = "Recife"
)

#Paramêtros normais + **kwargs
def cadastrar_cliente2(
          nome:str,
          email:str,
          **dados_adicionais
)->None:
     print(f"Nome:{nome}")
     print(f"Email:{email}")
     
     for k,v in dados_adicionais.items():
          print(f"{k.capitalize()}: {v.capitalize()}")

cadastrar_cliente2(
     nome="Programador",
     email="Programador@outlook.com",
     cidade="Recife",
     estado = "Pernanbuco",
     profissao = "Engenheiro de dados"
)           

# *args e **kwargs juntos 
def registrar_vendas(
          cliente:str,
          *produtos:str,
          **dados_adicionais
) -> None:
     print(f"Cliente: {cliente}")

     print("\nProdutos")
     for produto in produtos:
          print(f"- {produto.capitalize()}")
     
     print("\nInformaçoes da Venda")
     for k,v in dados_adicionais.items():
          print(f"{k.capitalize()}: {v}")

registrar_vendas(
     "programador",
     "Notebook",
     "Telefone",
     "Mouse",
     forma_pagamento="pix",
     vendedor="Renan Santos",
     entrega=True
)