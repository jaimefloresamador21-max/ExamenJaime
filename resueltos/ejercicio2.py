def pedir_cantidad():
    return int(input("Escriba una distancia en centímetros: "))


def convertir(cantidad):
    km = cantidad // 100000
    resto = cantidad % 100000
    m = resto // 100
    cm = resto % 100
    return km, m, cm


def iniciar2():
    print("CONVERTIDOR DE CM A KM, M Y CM")
    cantidad = pedir_cantidad()

    if cantidad <= 0:
        print("Escriba una distancia mayor que cero.")
    else:
        km, m, cm = convertir(cantidad)
        print(f"{cantidad} centímetros son {km} km {m} m {cm} cm.")


