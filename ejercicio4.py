"""
ENTRADA                                         SALIDA
+34-913724710-56                               913724710
"""
numero = input("ingrese un número de telefono con el siguiente formato +34-913724710-56 ")
telefono = numero.split("-")
print(telefono[1])