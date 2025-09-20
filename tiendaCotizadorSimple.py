print(".....Hola aqui te podemos ayudar a cotizar.....")
print("Te dejamos las opciones que tenemos ")
print("1: calcular el total con IVA ")
print("2: Calcular total con descuento + IVA")
print("3: Calcular precio unitario dado un total y cantidad")
print("4: Salir")

opcion = input("Elige la opcion de tu agrado (1-4)")

if opcion == "1":
    IVA = 16
    total = float(input("Dame tu total "))
    subtotal = total *100 / 16
    print(f"Tu subtotal sin IVA  es: {subtotal}")
    totaliva = 16*subtotal/100
    print(f"total con IVA es : {totaliva}")
    print(f"Tu iva es: {IVA}")

if opcion == "2":
    verano = 10
    saldos = 35
    BBAV = 5
    BANORTE =25
    descuento = verano + saldos + BBAV + BANORTE
    total = float(input("Dame el total de tu compra "))
    descuento1= descuento * total / 100
    print(f"El total con los descuentos asignas es: {descuento1} ")

if opcion == "3":
    cantidad = float(input("Dame la cantidad de articulos "))
    total = float(input("Dame el total de tu compra "))
    unitario = total / cantidad
    print(f"El precio unitaria es: {unitario} ")

if opcion =="4":
    print("Aqui no tengo lo que buscas ¨Adioa¨")
    





