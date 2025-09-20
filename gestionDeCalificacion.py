print("-------Hola aqui te podemos ayudar a saber tus calificaciones------")
print("Opciones disponibles")
print("1: Calcular tu promedio ")
print("2: Calcular calificacion Final con ponderacion ")
print("3: Mayor y menor calificacion ")
print("4: Verificar tu aprovacion o reprovacion ")

Opcion = input("Elige tu opcion: (1-4):  ")

if Opcion == "1":
    num1 = input("Calificacion del 1er parcial:  ")
    num2 = input("Calificacion del 2do parcial:  ")
    num3 = input("Calificacion del 3err parcial: ")
    num_int1 = int(num1) 
    num_int2 = int(num2)
    num_int3 = int(num3)
    Final = num_int1 + num_int2 + num_int3 
    promedio = Final / 3
    print(f"Tu promedio es: {promedio}")

if Opcion == "2":
    pondencia1 = float(input("Dame la pondencia del 1er parcial "))
    pondencia2 = float(input("Dame la pondencia del 2do parcial "))
    pondencia3 = float(input("Dame la pondencia del 3er parcial "))
    suma= pondencia1 + pondencia2 + pondencia3
    total= 100
    resultado = total/100*suma
    print(f"Tu pondencia final es: {resultado} ")
if Opcion =="3":
    calificacion=10
    calificacion = float(input("Dame tu calificacion Final  "))
    if calificacion  > 10:
        print("Aprovaste")
    elif calificacion < 7:
        print("Baja calificacion reprovaste tu calificacion es menor que 7")
    else:
        print("Buena calificacion es mayor que 7")        

if Opcion == "4":
    calificacion=10
    calificacion = float(input("Cual es tu calificacion  "))
    if calificacion  > 10:
        print("Aprovaste")
    elif calificacion < 7:
        print("Reprovaste")
    else:
        print("En hora buena as aprovado") 
