# DATOS QUE VA A USAR EL PROGRAMA:
# El contenido almacenado en un archivo de texto.
# PROBLEMA QUE RESUELVE:
# Leer la información guardada en un archivo
# y mostrarla en pantalla.
try:
    archivo = input("Ingrese el nombre del archivo que desea leer (con extensión .txt): ")
    
    with open(archivo, "r", encoding="utf-8") as archivo_leer:
        contenido = archivo_leer.read()
        print("Contenido del archivo:")
        print(contenido)
        
except FileNotFoundError:
    print("Error: El archivo no fue encontrado.")
except Exception as error:
    print(f"Ocurrió un error: {error}")