# Programa lanchonete

cardapio = ["Hamburguer", "Pizza", "Batata Frita", "Refrigerante", "Suco", "Milkshake"]

print("Itens do cardápio:")

for itens in cardapio:
    print(f"Produto: {itens}")



pedido = " "

while pedido.lower() != "fechar":
    pedido = input("Entre com o seu pedido: ")
    if pedido.capitalize() in cardapio:
        print(f"🍔 {pedido.capitalize()} adicionado ao pedido!")
    elif pedido.lower() == "fechar":
        print("Seu pedido está completo")
    else:
        print("Pedido não existente na lista. Tente novamente")
    
    
    
