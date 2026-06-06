#DATOS QUE VA A USAR EL PROGRAMA:
# Nombres de productos ingresados por el usuario.
# PROBLEMA QUE RESUELVE:
# Guardar productos en un archivo de texto sin borrar
# los registros anteriores.

try: 
    archivo = input("Ingrese el nombre del archivo donde desea agregar productos (con extensión .txt): ")
    
    with open(archivo, "a", encoding="utf-8") as archivo_agregar:
        while True:
            producto = input("Ingrese el nombre del producto (o 'salir' para terminar): ")
            if producto.lower() == "salir":
                break
            archivo_agregar.write(producto + "\n")
    
    print("Productos agregados correctamente al archivo.")
except Exception as error:
    print(f"Ocurrió un error: {error}")