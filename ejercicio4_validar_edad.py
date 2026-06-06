# DATOS QUE VA A USAR EL PROGRAMA:
# - La edad ingresada por el usuario.

# PROBLEMA QUE RESUELVE:
# Validar que la edad ingresada sea un número entero
# y evitar que el programa falle si el usuario escribe texto.

try:
    edad = int(input("Ingrese su edad: "))
    print(f"Su edad es: {edad}")
except ValueError:
    print("Error: Por favor, ingrese un número entero válido.")