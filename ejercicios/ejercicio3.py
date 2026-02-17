def pedir_datos():
    peso = float(input("Ingrese su peso en kg: "))
    estatura = float(input("Ingrese su estatura en metros: "))
    return peso, estatura


def calcular_imc(peso, estatura):
    imc = peso / (estatura ** 2)
    return round(imc, 2)


def iniciar3():
    peso, estatura = pedir_datos()
    
    if estatura <= 0:
        print("La estatura debe ser mayor que cero.")
    else:
        imc = calcular_imc(peso, estatura)
        print(f"Tu índice de masa corporal es {imc}")

        if imc < 18.5:
            print("Interpretación: Bajo peso")
        elif imc < 25:
            print("Interpretación: Peso normal")
        elif imc < 30:
            print("Interpretación: Sobrepeso")
        else:
            print("Interpretación: Obesidad")


