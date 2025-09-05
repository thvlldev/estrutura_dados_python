# 1. **Crie uma função `exibir_cardapio()`:** Esta função deve criar o dicionário do cardápio e usar um loop `for` para imprimi-lo na tela.
# 2. **Crie uma função `receber_pedido()`:** Esta função deve conter o loop `while` que recebe os sabores do cliente e os armazena em uma lista. Ela deve **retornar** a lista de pedidos.
# 3. **Crie uma função `calcular_total()`:** Esta função deve receber a lista de pedidos e o dicionário do cardápio como **parâmetros**. Ela deve calcular o valor total e **retornar** o resultado.
# 4. **Execute o fluxo:** No código principal, chame as funções na ordem correta para simular o processo de pedido: `exibir_cardapio()`, `receber_pedido()`, `calcular_total()` e, por fim, imprima o total final.

def exibir_cardapio():

    cardapio = {
    "Mussarela": 30.00,
    "Calabresa": 32.00,
    "Pepperoni": 30.00,
    "Quatro Queijos": 25.00,
    "Romeu e Julieta": 35.00
}
    
    print(" --- Cardápio Completo ---")
    for pizza,preco in cardapio.items():
        print(f"🍕 {pizza}: R$ {preco:.2f}")

    return cardapio

    


def receber_pedido(cardapio):
        pedido = []   
        sabor = ""
        while sabor != "sair":

            sabor = input("Digite o sabor que deseja: ")
            if sabor in cardapio:
                 pedido.append(sabor)
                 print(f"✅ {sabor} adicionado ao pedido!")
            elif sabor.lower() == "sair":
                print("Pedido finalizado.")
            else:
                 print("❌ Esse sabor não existe. Tente novamente")

        return pedido

            

def calcular_total(cardapio, pedido):
        valor_total = 0
        for sabor in pedido:
                valor_total += cardapio[sabor]
        print(valor_total)

    
cardapio = exibir_cardapio()

pedido = receber_pedido(cardapio)

calcular_total(cardapio, pedido) 