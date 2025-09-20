print("------Calculadora de Palabras----")
print("Menu de opciones")
print("1. Contar caracteres")
print("2. pasar a MAYUSCULAS")
print("3. Pasar a minusculas")
print("4. contar cuantas veces aparace una letra")
print("5. Remplazasr una letra por otra")
print("6. unir cada letra con guiones")
print("7. sumar la longitud de dos sentencia ")
print("8. salir")

texto = input ("ingresa una palabra o centencia: ")
opcion = input("Elige una opcion del menu (1-8): ")

if opcion == "1":
    #Indentacion, es caracteristica principal de Python
    #Nos indica que esta linea depende de la "Linea Padre"
    #La linea que esta No intentada anterior.
    #esta linea es un comentario, por tanto no se ejecuta.
    conteoCaracteres = len(texto)
    print ("Numero de caracteres: "+str(len(texto)))
    print("Numero de caracteres:", conteoCaracteres)
    print(f"Numero de caracteres: {conteoCaracteres}")
    print(f"Numero de caracteres: {len(texto)}")

elif opcion == "2":
    print(f"Pasar a MAYUSCULAS" (texto))

   
elif opcion == "3":
    print(f"para minusculas: {texto.lower()}")

elif opcion == "4": 
    letra = input("Que letra te interesa?")    
    print(f"La letra {letra} aparece {texto.count(letra)} veces")
          
elif opcion =="5":
    letraRemplazar =input("Letra que quieres remplazar:")
    letraRemplazo = input("Por que quieres remplazar.")
    print(f"Remplazo: {texto.replace(letraRemplazar, letraRemplazo)}")

            
elif opcion =="6":
    print(f"Uniendo con guiones: {"-".join(texto)}")

elif opcion =="7":
    texto2=input("Dame otro texto: ")
    longitud= len(texto) + len(texto2)
    print(f"La suma de longitudes es: {longitud}")
    
           
elif opcion =="8":
      print("Procesando...")
      print("Adios :)")
else:
    print("Opcion incorrecta, debes elejir una opcion del menu, Adios") 

