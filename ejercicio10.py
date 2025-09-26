"""
ENTRADA                                                                SALIDA
pan, papas, jabon, frijoles, carne, lechuga                             -pan
                                                                        - papas
                                                                        - jabon
                                                                        - frijoles
                                                                        - carne
                                                                        - lechuga
"""
cesta = input("ingrese los productos de su cesta de compras separados por comas ")
productos = cesta.split(",")
for i in productos:
    print(f"-{i}")