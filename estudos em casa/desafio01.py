# 1. **Exiba um cardápio:** Crie um **dicionário** para armazenar o cardápio da pizzaria, contendo pelo menos 5 sabores e seus respectivos preços (por exemplo, `{"Mussarela": 30.00, "Calabresa": 32.00}`).
# 2. **Receba o pedido:** Use um **loop `while`** para permitir que o cliente adicione vários sabores ao pedido. O loop deve continuar até que o cliente digite "sair". Armazene os sabores escolhidos em uma **lista**.
# 3. **Calcule o total:** Percorra a lista de pedidos com um **loop `for`** e calcule o valor total a ser pago, somando os preços de cada pizza com base no dicionário do cardápio.
# 4. **Imprima o resumo:** Ao final do pedido, imprima um resumo formatado, mostrando cada pizza pedida e o valor total final.

cardapio = {
    "Mussarela": 30.00,
    "Calabresa": 32.00,
    "Pepperoni": 30.00,
    "Quatro Queijos": 25.00,
    "Romeu e Julieta": 35.00
}

pedido = []
sabor = ""
print("Faça seu pedido!")
while sabor.lower() != "sair":

        sabor = input("Escolha um sabor: ")
        if sabor in cardapio:
            pedido.append(sabor)
            print(f"🍕 {sabor} adicionado ao pedido!")
        elif sabor.lower() == "sair":
             print("🧑‍🍳 Pedido finalizado!")
        else:
            print("❌ Sabor não incluso no cardápio. Tente novamente")

valor_total = 0

for sabor in pedido:
     if pedido:
          valor_total += cardapio[sabor]
    
print("Seu pedido foi:")
for itens in pedido:
     print(f" 🍕 {itens}")



print(f"🛒 O valor a se pagar é: R${valor_total:.2f}")