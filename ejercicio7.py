"""
ENTRADA                                  SALIDA
sauleduadobonilla@gmail.com             sauleduadobonilla@ceu.es
"""
correo = input("ingrese su correo electronico ")
Ncorreo = correo.split("@")

Nuevo_Correo = Ncorreo[0]+"@ceu.es"
print(Nuevo_Correo)