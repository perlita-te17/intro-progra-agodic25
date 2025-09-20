print("________Hola Bienvenido a nuentro banco_________")
print("Tu saldo actual es de:   ($1,340)")
print("___Te dejo con el menu___")
print("1: Consultar saldo")
print("2: Retirar")
print("3: Depositar")
print("4: salir")

opcion = input(" Opcion (1-4) : ")

if opcion == "1":
    if opcion == "1":
        consultarSaldo = (1,340)
        print(f"Tu saldo actual es :{consultarSaldo}")

if opcion == "2":
        cantidad = float(input("Cantidad que desea retirar   "))
        retiro = 1,340 - cantidad
        print(f"Tu nuevo saldo es de :{retiro}")
        retiro = 1,340 + cantidad
        print(f"Tu saldo no es suficiente:{retiro}")

if opcion == "3":
    depositar = float(input("Cual es la cantidad que desea depositar   "))
    deposito = 1,340 + depositar
    print(f"Tu saldo ahora es de: {deposito}")

if opcion == "4":
    print(f"Gacias por venir asta la proxima")
    

