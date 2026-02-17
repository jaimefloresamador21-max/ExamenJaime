def pedir():
    return float(input("Escriba un número: ")), float(input("Escriba otro número: "))


def comparar(n1, n2):
    if n1 == n2:
        print("Los dos números son iguales")
    elif n1 > n2:
        print("Mayor:", n1)
        print("Menor:", n2)
    else:
        print("Mayor:", n2)
        print("Menor:", n1)


def iniciar1():
    a, b = pedir()
    comparar(a, b)



