import math


def rectangulo(largo: float, ancho: float):
    if largo <= 0 or ancho <= 0:
        return "Las dimensiones deben ser positivas"
    perimetro = 2 * (largo + ancho)
    area = largo * ancho
    return {"perimetro": perimetro, "area": area}


def triangulo(lado_a: float, lado_b: float, lado_c: float, base: float, altura: float):
    if any(x <= 0 for x in (lado_a, lado_b, lado_c, base, altura)):
        return "Todos los valores deben ser positivos"
    if (lado_a + lado_b <= lado_c) or (lado_a + lado_c <= lado_b) or (lado_b + lado_c <= lado_a):
        return "Los lados no forman un triángulo"
    perimetro = lado_a + lado_b + lado_c
    area = (base * altura) / 2
    return {"perimetro": perimetro, "area": area}


def circulo(radio: float):
    if radio <= 0:
        return "El radio debe ser positivo"
    circunferencia = 2 * math.pi * radio
    area = math.pi * radio * radio
    return {"circunferencia": circunferencia, "area": area}


def cubo(lado: float):
    if lado <= 0:
        return "El lado debe ser positivo"
    area_superficial = 6 * lado * lado
    volumen = lado * lado * lado
    return {"areaSuperficial": area_superficial, "volumen": volumen}


def prisma_rectangular(largo: float, ancho: float, altura: float):
    if largo <= 0 or ancho <= 0 or altura <= 0:
        return "Las dimensiones deben ser positivas"
    area_superficial = 2 * (largo * ancho + largo * altura + ancho * altura)
    volumen = largo * ancho * altura
    return {"areaSuperficial": area_superficial, "volumen": volumen}


def solido_irregular(volumen_inicial: float, volumen_final: float):
    if volumen_inicial < 0 or volumen_final <= volumen_inicial:
        return "Verifique los niveles de volumen"
    volumen_solido = volumen_final - volumen_inicial
    return {"volumenSolido": volumen_solido}