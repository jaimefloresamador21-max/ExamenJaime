import resueltos.ejercicio1 as fn1
import resueltos.ejercicio2 as fn2
import ejercicios.ejercicio3 as fn3

def menuPrincipal():
    while True:
        print("::Menú::")
        print("1. ejercicio 1")
        print("2. ejercicio 2")
        print("3. ejercicio 3")
        print("4.Salir")
        op = int(input("ingrese la opcion:"))
        match(op):
            case 1:
               fn1.iniciar1()
               print()
            case 2:
               fn2.iniciar2()
               print()
            case 3:
               fn3.iniciar3()
               print()
            case 4:
               print("Adíos")
               break
            case _:
                print("Opción invalida, ingrese el valor correcto")
                print()
               