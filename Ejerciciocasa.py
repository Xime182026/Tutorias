#Escribir un programaque pregunte al usuario du edad y muestre por pantalla si es mayor de edad o no.
#Nesecidad: saber si el numero que ingresa el usuario corresponde a la mayoria de edad 
#mayoria de edad colombia
#Verificacion de la edad (entrada) vs mayoria de edad 
#variable de la mayoria de edad, variable dato introducido por el ususario

"""edad = int(input("Ingrese su edad: "))
if edad >= 18:
    print("Es mayor de edad: ", edad)
else:
    print("Es menor de edad")"""

#Escribir un programa que pregunte al usuario su nombre y su edad, y luego muestre por pantalla un mensaje que diga "Hola [nombre], tienes [edad] años".
#Nesecidad: saber el nombre y la edad del usuario para mostrar el mensaje personalizado 
#Entrada del nombre y edad del usuario

nombre=input("Ingrese su nombre: ")
edad=int(input("Ingrese su edad: "))
if edad >= 18: 
    print("hola" , nombre , "tienes" , edad , "años eres mayor de edad")
else:
    print("hola" , nombre , "tienes" , edad , "años eres menor de edad")


