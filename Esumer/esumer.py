# Numericos
# Enteros 
# Decimales (float)

# Texto (String) -> 'a', 'palabra', 'una frase'

# booleano (boolean) - True, False

# Listas

# compras = ["Leche", "Pan", "Carne", "Pollo", "Azucar",'Kumis', 'Jamón']
# print(compras[6])
# print(compras[3])
# compras.append(input("Ingrese otro elemento "))
# print(compras)

# compras = ["Leche", "Pan", "Carne", "Pollo"]

# nuevo = input("Escribe un nuevo producto: ")

# compras.append(nuevo)

# print(compras)

# Agregar elementos a una lista
# compras.append("atun")

# Editar un elemento dentro de una lista
# print(compras)
# compras[1] = "Pescado"
# print(compras)

# print(compras)
# compras.remove("Cereal")
# print(compras)

# print("")
# print(compras[1]) # -> "Pan"
# print(compras[2]) # -> "Carne"
# print(compras[3]) # -> "Pollo"


# compras = ["Leche", "Pan", "Carne", "Pollo", "Azucar", "Kumis", "Jamón"]

# for compra in compras:
#     print(f"Ya compraste el ingrediente: {compra}")

# Necesito un software que dadas 5 edades, y me diga cuales pueden votar y cuales no, y a al vez que me diga cuantos pueden votar

# edad1 = int(input("Ingrese la primera edad: "))
# edad2 = int(input("Ingrese la segunda edad: "))
# edad3 = int(input("Ingrese la tercera edad: "))
# edad4 = int(input("Ingrese la cuarta edad: "))
# edad5 = int(input("Ingrese la quinta edad: "))

# pueden_votar = 0
# no_pueden_votar = 0

# print("\n--- RESULTADOS ---")

# if edad1 >= 18:
#     print(f"Persona 1: {edad1} años - Puede votar")
#     pueden_votar += 1
# else:
#     print(f"Persona 1: {edad1} años - No puede votar")
#     no_pueden_votar += 1

# if edad2 >= 18:
#     print(f"Persona 2: {edad2} años - Puede votar")
#     pueden_votar += 1
# else:
#     print(f"Persona 2: {edad2} años - No puede votar")
#     no_pueden_votar += 1

# if edad3 >= 18:
#     print(f"Persona 3: {edad3} años - Puede votar")
#     pueden_votar += 1
# else:
#     print(f"Persona 3: {edad3} años - No puede votar")
#     no_pueden_votar += 1

# if edad4 >= 18:
#     print(f"Persona 4: {edad4} años - Puede votar")
#     pueden_votar += 1
# else:
#     print(f"Persona 4: {edad4} años - No puede votar")
#     no_pueden_votar += 1

# if edad5 >= 18:
#     print(f"Persona 5: {edad5} años - Puede votar")
#     pueden_votar += 1
# else:
#     print(f"Persona 5: {edad5} años - No puede votar")
#     no_pueden_votar += 1

# print("\n--- TOTAL ---")
# print(f"Personas que pueden votar: {pueden_votar}")
# print(f"Personas que no pueden votar: {no_pueden_votar}")

edades = [34,17, 15, 23, 65]
total_edades = 0

for edad in edades: 
    if edad >= 18:
        total_edades = total_edades + 1
        
print(f"Hay {total_edades} edades que son mayores de edad.")