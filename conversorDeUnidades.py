print("........Bienvenido al conversor de unidades........")

print("Te damos las sigientes opciones que tenemos")

print(" 1: Temperaturas ")
print(" 2: Longitud")
print(" 3: Masa")
print(" 4: Salir")

opcion = input("Dame tu opcion (1-4) : ")

if opcion == "1":
    print(" 1: Temperatura de Celsius a Fahrenheit")
    print(" 2: Temperatura de Fahrenheit a Celsius")
   
    Temperatura = input("Cual te interesa (1-2)")
    if Temperatura == "1":
        opcion = float(input("Dame la temperatura (Celsius)"))
        conversion = 0 + opcion * 9/5 + 32
        print(f"Fahrenheit =  {conversion}")
    if Temperatura == "2":
        opcion = float(input("Dame la temperatura (Fahrenheit)"))
        conversor = 32 + opcion - 32 * 5/9
        print(f"Celsius = {conversor}")

if opcion == "2":
    print("1: Longitud de Metros a Centimetros")
    print("2: Longitud de Centimetros a Metros")
    Longitud = input("Cual te interesa (1-2) ")
    if Longitud == "1" :
        Longitud = float(input("Dame los Metros  "))
        convercion = Longitud * 100
        print(f"En centimetros es : {convercion} ")
    if Longitud == "2":
        Longitud = float(input("Dame tus Centimetros  "))
        conversor = Longitud / 100
        print(f"En metros son::  {conversor}")

if opcion == "3": 
    print("1: Masa: de Kilogramos a Gramos   ")
    print("2: Masa: de Gramos a Kilogramos   ")
    masa = input("Elige tu opcion (1-2)  ")
    if masa == "1":
        masa = float(input("Dame tus kilogramos  "))
        kilogramos = masa * 1000
        print(f"Tus Gramos son :  {kilogramos} ")
    if masa == "2":
        masa = float(input("Dame tus Gramos   "))
        gramos = masa / 1000
        print(f" Tus kilogramos son : {gramos}  ")
if opcion == "4":
    print("Lo siento por no tener lo que buscas ")






