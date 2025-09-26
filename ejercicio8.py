"""
ENTRADA                                                   SALIDA
4.99                                                     la cantidad de euros que ingresó es de 4 
                                                         la cantidad de centimos que ingresó es de 99
"""
Precio = float(input("¿Cual es el precio de su producto en Euros? "+"(ingrese 2 decimales)"))
Precio_deci = round(Precio,2)
Precio_deci= str(Precio_deci)
Precio_deci= Precio_deci.split(".")
Euro = Precio_deci[0]
Centimos = Precio_deci[1]
print(f"la cantidad de euros que ingresó es de {Euro} ")
print(f"la cantidad de centimos que ingresó es de {Centimos}")