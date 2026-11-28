pedidos = [20000, 35000, 15000, 40000, 30000]
limite = 30000
total = 0
contador = 0

for pedido in pedidos:
    total = total + pedido

    if pedido <= limite:
        contador = contador + 1
print(total)
print(contador)