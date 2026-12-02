print("=============================================")
print("               calculadereitor 3000          ")
print("=============================================")

while True:
    print("")
    print("¿Que operacion quiere realizar")
    print("1. multiplicar")
    print("2.dividir")
    print("3.restar")
    print("4.sumar")
    print("5.salir")
    print("------------------------------")

    opcion=input("ELIGE UNA OPCION:")

    if opcion ==  "1":
        num1=input("ingresa el primer numero:")
        num1=int(num1)
        num2=input("ingresa el segundo numero:")
        num2=int(num2)
        print("el resultado es;",num1 * num2)

    elif opcion == "2":
        num1=input("ingresa un numero:")
        num1=int(num1)
        num2=input("ingresa un numero:")
        num2=int(num2)
        print("el resultado es;",num1 / num2)

    elif opcion == "3":
        num1=input("ingresa un numero:")
        num1=int(num1)
        num2=input("ingresa un numero:")
        num2=int(num2)
        print("el resultado es;",num1 - num2)

    elif opcion == "4":
        num1=input("ingresa un numero:")
        num1=int(num1)
        num2=input("ingresa un numero:")
        num2=int(num2)
        print("el resultado es;",num1 + num2)

    elif opcion =="5":
        print("=====Gracias por no usarme y hasta pronto=====")
        break

    else:
        
        print("opcion in correcta intentar nuevamente ")


print("===========================================")
print("           HASta LUEGop                    ")
print("===========================================")