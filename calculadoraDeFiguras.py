#from math import * #Nos importamos toda la librería
#from math import sqrt, pi #aquí importamos la función de raíz cuadrada y el valor de pi
from math import pi #importamos solo el valor de la constate pi

print("---- Bienvenida a mi Calculadora de Figuras ---")
print("-°-°-°- Menú de figuras -°-°-°-")
print("1. Cubo")
print("2. Prisma")
print("3. Pirámide")
print("4. Cilindro")
print("5. Cono")
print("6. Esfera")

figura = input("Figura (1-6): ")

print("-°-°-°- Menú de opciones -°-°-°-")
print("1. Calcular el área")
print("2. Calcular el volumen")
print("3. Calcular ambos")
print("4. Salir")

opcion = input("Opción (1-4): ")

if opcion == "1": #Este if controla qué quiere el usuario calcular.
    if figura == "1": #Este if aninado controla la figura para calcular el área.
        lado = float(input("Lado (cm):"))
        areaCubo = 6*lado**2
        print(f"El área del cubo es: {areaCubo:.2}")
       
    if figura == "2":
        lado = float (input("Lado (cm):"))
        altura = float(input("altura(cm):"))
        areaPristma = 2* lado + lado * altura
        print(f"El area del prisma es : {areaPristma}")
        
    if figura == "3":
        Ab = float(input("Ab (cm)"))
        Pb = float(input("Pb (cm)"))
        h = float(input("h (cm)"))
        ap = float(input("ap (cm)"))
        areaPiramide = Ab + Pb * ap / 2
        print(f"El area de la piramide es :{areaPiramide}")
        
        
    elif figura == "4":
        r= float(input("Radio (cm)"))
        h= float(input("Altura (cm)"))
        areaCilindro = 2 * pi * r * r + h 
        print(f"El area de un cilindro es: {areaCilindro}")

        
    elif figura == "5":
        r = float(input("Radio (cm)"))
        g = float(input("Generatiz (cm)"))
        areaCono = 2 * pi * r *(r + g)
        print(f"El area del cono es: {areaCono}")

   
    elif figura == "6":
        r = float(input("Radio (cm)"))
        areaEsfera = 4 * pi * r**2
        print(f"El area de una esfera es: {areaEsfera}")


    else:

        print("No conozco esa figura. ")
elif opcion == "2":
    if figura == "1": #Este if aninado controla la figura para calcular el volumen.
        lado = float(input("Lado (cm):"))
        volumenCubo = lado**3
        print(f"El volumen del cubo es: {volumenCubo:.4}")
   
    elif figura == "2":
        altura = float (input("Altura (cm)"))
        areaBaja = float (input("AreaBaja (cm)"))
        volumenPrisma = altura*areaBaja
        print(f"El volumen del prisma es:{volumenPrisma}")

    elif figura == "3":
        Ab = float(input("Ab (cm)"))
        h = float(input("h (cm)"))
        volumenPiramide = 1/3 * Ab * h 
        print(f"El volumen de la piramide es:{volumenPiramide}")

    elif figura == "4":
        r = float(input("Radio (cm)"))
        h = float(input("Altura (cm)"))
        volumenCilindro = pi * r **2 * h 
        print(f"El volumen del cilindro es:{volumenCilindro}")


    elif figura == "5":
        r = float(input("Radio (cm)"))
        h = float(input("Altura (cm)"))
        volumenCono = 1/3 *pi *r **2 *h 
        print(f"El volmen de un cono es: {volumenCono}")

    elif figura == "6":
        r = float(input("Radio (cm)"))
        volumenEsfera = 4/3 * pi * r**3
        print(f"El volumen de una esfera es: {volumenEsfera}")


    else:
        print("No conozco esa figura. ")
elif opcion == "3":
    if figura == "1": #Este if aninado controla la figura para calcular ambos.
        lado = float(input("Lado (cm):"))
        areaCubo = 6*lado**2
        print(f"El área del cubo es: {areaCubo:.2}")
        volumenCubo = lado**3
        print(f"El volumen del cubo es: {volumenCubo:.2}")
   
    elif figura == "2":
        lado = float (input("Lado (cm):"))
        altura = float(input("altura(cm):"))
        areaPristma = 2* lado + lado * altura
        print(f"El area del prisma es : {areaPristma: .2}")
        altura = float (input("Altura (cm)"))
        areaBaja = float (input("AreaBaja (cm)"))
        volumenPrisma = altura*areaBaja
        print(f"El volumen del prisma es:{volumenPrisma:.2}")
        

    elif figura == "3":
        Ab = float(input("Ab (cm)"))
        Pb = float(input("Pb (cm)"))
        h = float(input("h (cm)"))
        ap = float(input("ap (cm)"))
        areaPiramide = Ab + Pb * ap / 2
        print(f"El area de la piramide es :{areaPiramide}")
        Ab = float(input("Ab (cm)"))
        h = float(input("h (cm)"))
        volumenPiramide = 1/3 * Ab * h 
        print(f"El volumen de la piramide es:{volumenPiramide}")


        
    elif figura == "4":
        r= float(input("Radio (cm)"))
        h= float(input("Altura (cm)"))
        areaCilindro = 2 * pi * r * r + h 
        print(f"El area de un cilindro es: {areaCilindro}")
        r = float(input("Radio (cm)"))
        h = float(input("Altura (cm)"))
        volumenCilindro = pi * r **2 * h 
        print(f"El volumen del cilindro es:{volumenCilindro}")


    
    elif figura == "5":
        r = float(input("Radio (cm)"))
        g = float(input("Generatiz (cm)"))
        areaCono = 2 * pi * r *(r + g)
        print(f"El area del cono es: {areaCono}")
        r = float(input("Radio (cm)"))
        h = float(input("Altura (cm)"))
        volumenCono = 1/3 *pi *r **2 *h 
        print(f"El volmen de un cono es: {volumenCono}")

    elif figura == "6":
        r = float(input("Radio (cm)"))
        areaEsfera = 4 * pi * r**2
        print(f"El area de una esfera es: {areaEsfera}")
        r = float(input("Radio (cm)"))
        volumenEsfera = 4/3 * pi * r**3
        print(f"El volumen de una esfera es: {volumenEsfera}")
        

    else:
        print("No conozco esa figura. ")
elif opcion == "4":
    print("Hastal luego =)")
else:
    print("Opción incorrecta, adiós. =D")