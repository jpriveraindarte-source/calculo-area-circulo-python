# #Paso 1: Solciitar al usaurio que ingrese el radio del circulo




import math


radio = float(input("Por favor ingrese el radio del circulo: "))
#es float porque puede ser con decimales la entrada


#Paso 2: Calcular el área del circulo utiizando la formula area = π * radio^2

area = math.pi * (radio**2)

#Paso 3 Mostrar al usuario el área calculada

print("El área del círculo con radio: ",radio, "es", area )

