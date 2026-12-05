# Mandongas recibe una lista de gastos y tiene que verificar el total de esos
# gastos, y luego contar cuantos de esos gastos son menores al limite establecido
# (30.000).

gastos = [10000, 30000, 50000]


def calcular_total(gastos):
    total = 0
    for costo in gastos:
        total += costo
    return total


def contar_dentro_limite(gastos, limite):
    cantidad = 0
    for costo in gastos:
        if costo < limite:
            print("cumple")
            cantidad += 1
    return cantidad


def pedir_limite(por_defecto=30000):
    while True:
        entrada = input(f"Límite (Enter para {por_defecto}): ").strip()
        if entrada == "":
            return por_defecto
        try:
            limite = int(entrada.replace(".", ""))
            if limite <= 0:
                print("El límite debe ser mayor que cero.")
                continue
            return limite
        except ValueError:
            print("No puedes ingresar un string como límite, escribe un número.")


def agregar_gastos(gastos):
    while True:
        nuevo = input("Agregar gasto (o Enter para continuar): ").strip()
        if nuevo == "":
            break
        try:
            valor = int(nuevo.replace(".", ""))
            if valor < 0:
                print("El gasto no puede ser negativo.")
                continue
            gastos.append(valor)
        except ValueError:
            print("Ingresa un número válido.")


def formato_moneda(valor):
    return f"${valor:,}".replace(",", ".")


agregar_gastos(gastos)
limite = pedir_limite(30000)

total = calcular_total(gastos)
cantidad = contar_dentro_limite(gastos, limite)

print(f"Total: {formato_moneda(total)}")
print(f"Cantidad menores a {formato_moneda(limite)}: {cantidad}")