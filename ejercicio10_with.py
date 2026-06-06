# DATOS QUE VA A USAR EL PROGRAMA:
# Dos líneas de texto que se guardarán en un archivo.
# PROBLEMA QUE RESUELVE:
# Escribir información en un archivo y luego leerla
# utilizando la estructura with, que cierra el archivo
# automáticamente al finalizar su uso.

try: 
    archivo = input("Ingrese el nombre del archivo (con extensión .txt): ")
    
    with open(archivo, "w", encoding="utf-8") as archivo_escribir:
        linea1 = input("Ingrese la primera línea de texto: ")
        linea2 = input("Ingrese la segunda línea de texto: ")
        archivo_escribir.write(linea1 + "\n")
        archivo_escribir.write(linea2 + "\n")

    print("Archivo creado y datos guardados correctamente.")

    with open(archivo, "r", encoding="utf-8") as archivo_leer:
        contenido = archivo_leer.read()
        print("Contenido del archivo:")
        print(contenido)
except Exception as error:
    print(f"Ocurrió un error: {error}")