# DATOS QUE VA A USAR EL PROGRAMA:
# Dos líneas de texto que se guardarán en un archivo.
# PROBLEMA QUE RESUELVE:
# Crear un archivo de texto y escribir información
# dentro de él.

try:
    archivo = input("Ingrese el nombre del archivo (con extensión .txt): ")
    
    archivo = open(archivo, "w", encoding="utf-8")
    linea1 = input("Ingrese la primera línea de texto: ")
    linea2 = input("Ingrese la segunda línea de texto: ")
    archivo.write(linea1 + "\n")
    archivo.write(linea2 + "\n")
    archivo.close()

    print("Archivo creado y datos guardados correctamente.")

except Exception as error:
    print(f"Ocurrió un error: {error}")