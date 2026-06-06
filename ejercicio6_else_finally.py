# DATOS QUE VA A USAR EL PROGRAMA:
#Un número entero ingresado por el usuario.
#
# PROBLEMA QUE RESUELVE:
# Validar que el usuario ingrese un número entero
# utilizando la estructura completa de manejo de
# excepciones: try, except, else y finally.

try:
    numero = int(input("Ingrese un número entero: "))
    
except ValueError:
    print("Error: Debe ingresar un número entero válido.")
else:
    print(f"El número ingresado es: {numero}")
finally:
    print("Proceso completado.")