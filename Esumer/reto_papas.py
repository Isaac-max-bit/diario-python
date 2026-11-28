def caja_del_dia(pedidos, limite=30000):
    suma = 0
    cantidad = 0

    for pedido in pedidos:
        suma = suma + pedido
        if pedido <= limite:
            cantidad = cantidad + 1

    print("\n=== RESUMEN: CAJA DEL DÍA ===")
    print(f"Total vendido: {suma}")
    print(f"Pedidos dentro del límite ({limite}): {cantidad}")
    print("===============================\n")
    return suma, cantidad


def procesar_pedido(historial_pedidos=None):
    print("\n¡Bienvenido a Night-city papas!\n")

    # Definición de la carta de platos con sus precios y tiempos de preparación
    carta = {
        "papas ropa vieja": {"precio": 24000, "tiempo": 20},
        "papas locas": {"precio": 20000, "tiempo": 18},
        "picada gigante": {"precio": 30000, "tiempo": 25},
        "arepa rellena": {"precio": 15000, "tiempo": 10},
    }

    print("=== MOSTRAR CARTA ===")
    for plato, info in carta.items():
        print(
            f"- {plato.capitalize()}: ${info['precio']:,.0f} - {info['tiempo']}"
            " minutos"
        )
    print("=========================\n")

    # Datos previos del pedido
    nombre = input("Ingrese su nombre: ").strip()
    antojo = input("Ingrese el plato deseado (antojo): ").strip().lower()

    try:
        minutos_disponibles = int(
            input("Ingrese sus minutos disponibles (tiempo de espera): ")
        )
    except ValueError:
        print("Error: Los minutos deben ser un valor numérico.")
        return None

    es_del_barrio = (
        input("¿Es del barrio? (Sí / No): ").strip().lower() in ["sí", "si", "s"]
    )

    if antojo not in carta:
        print(f"\n¡Hola {nombre}! No hay opción (El plato ingresado no existe).")
        return None

    plato_seleccionado = carta[antojo]
    tiempo_prep = plato_seleccionado["tiempo"]
    precio_sugerido = plato_seleccionado["precio"]

    if es_del_barrio:
        precio_sugerido = int(precio_sugerido * 0.9)  # Descuento del 10%
        estado_barrio = "Aplicado descuento del 10% por ser del barrio"
    else:
        estado_barrio = "Se mantiene el precio original"

    if minutos_disponibles < tiempo_prep:
        print(
            f"\n¡Hola {nombre}! No hay opción (No cuentas con los minutos"
            f" suficientes para preparar {antojo})."
        )
        return None

    # =========================================================================
    # PASO 1: Recibe y convierte las cuatro entradas en pesos enteros
    # =========================================================================
    try:
        plato_1 = int(
            input(
                f"Precio del plato 1 (pesos enteros, sugerido {precio_sugerido}): "
            )
        )
        plato_2 = int(input("Precio del plato 2 (pesos enteros): "))
        domicilio = int(input("Valor del domicilio (pesos enteros): "))
        efectivo = int(
            input("Efectivo entregado por el cliente (pesos enteros): ")
        )
    except ValueError:
        print("Error: Todos los valores de precios y efectivo deben ser números enteros.")
        return None

    # =========================================================================
    # PASO 2: Primero el total (sin efectivo), después el saldo (efectivo - total)
    # =========================================================================
    total = plato_1 + plato_2 + domicilio
    saldo = efectivo - total

    # =========================================================================
    # PASO 3 y PASO 4: Salida con etiquetas legibles
    # =========================================================================
    print(
        f"\n¡Hola {nombre}! Tu pedido de '{antojo.capitalize()}' ha sido"
        " confirmado."
    )
    print(
        f"• Tiempo requerido: {tiempo_prep} minutos (tienes"
        f" {minutos_disponibles})."
    )
    print(f"• Estado: {estado_barrio}.")
    print(f"Total: {total}")
    print(f"Saldo: {saldo}")

    if historial_pedidos is not None:
        historial_pedidos.append(total)

    return total


def ejecutar_pruebas_reto():
    limite = 30000
    pruebas = [
        ("A (base)", [20000, 35000, 15000, 40000, 30000]),
        ("B (otra longitud)", [10000, 30000, 50000]),
        ("C (vacía)", []),
        ("D (un elemento)", [30000]),
        ("E (cero)", [0, 40000]),
    ]

    for nombre_prueba, lista_pedidos in pruebas:
        print(f"--- Prueba {nombre_prueba}: {lista_pedidos} ---")
        caja_del_dia(lista_pedidos, limite)


def menu_principal():
    pedidos_del_dia = [20000, 35000, 15000, 40000, 30000]
    limite = 30000

    while True:
        print("\n=== NIGHT-CITY PAPAS — MENÚ PRINCIPAL ===")
        print("1. Procesar un nuevo pedido y sumarlo a la caja del día")
        print("2. Ver resumen de la caja del día actual")
        print("3. Ejecutar las 5 pruebas del reto (Sesión 5)")
        print("4. Salir")
        opcion = input("Elige una opción (1-4): ").strip()

        if opcion == "1":
            procesar_pedido(pedidos_del_dia)
        elif opcion == "2":
            print(f"\nPedidos registrados: {pedidos_del_dia}")
            caja_del_dia(pedidos_del_dia, limite)
        elif opcion == "3":
            ejecutar_pruebas_reto()
        elif opcion == "4":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    menu_principal()