# DATOS QUE VA A USAR EL PROGRAMA:
# Dos números ingresados por el usuario.
# PROBLEMA QUE RESUELVE:
# Realizar una división de forma segura,
# controlando errores como división entre cero
# o ingreso de datos incorrectos.

try:
    # Solicitar los números
    numero1 = float(input("Ingrese el primer número: "))
    numero2 = float(input("Ingrese el segundo número: "))

    resultado = numero1 / numero2

    print(f"El resultado de la división es: {resultado}")

except ZeroDivisionError:
    print("Error: No se puede dividir para cero.")

except ValueError:
    print("Error: Debe ingresar únicamente valores numéricos.")

except Exception as error:
    print(f"Ocurrió un error inesperado: {error}")