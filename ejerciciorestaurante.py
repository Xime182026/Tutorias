#crear un menu de un restaurante con 3 opciones, el usuario debe elegir una opcion y el programa debe mostrar el precio de la opcion elegida.
#Nesecidad: mostrar el menu del restaurante, recibir la opcion elegida por el usuario, mostrar el precio de la opcion elegida

menu="""Bienvenido a su restaurante "Brisa Colonial"
Menu
1.hamburgueza
2.Pizza
3.Salchipapas
"""
print(menu)
 
opciones = int(input("Seleccione su opcion: "))
hamburgueza = 20000
pizza = 18000
salchipapas = 140000
if opciones ==  1 :
    print("El costo de la hambuergueza es : $ ", hamburgueza)
elif opciones == 2:
    print(" El costo es: ", pizza)
elif opciones == 3:
    print("El costo e: " ,salchipapas)
else:
   print("Seleccione una opcion valida: ")

