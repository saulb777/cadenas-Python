"""
ENTRADA                                                               SALIDA
06/10/2007                                                             día = 06
                                                                       mes = 10
                                                                       año = 2007

"""
fecha = input("ingrese su fecha de nacimiento en formato: formato dd/mm/aaaa ")

datos = fecha.split("/")

print(f"día = {datos[0]}")
print(f"mes = {datos[1]}")
print(f"año = {datos[2]}")