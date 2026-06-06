# DATOS QUE VA A USAR EL PROGRAMA:
# Nombre del estudiante, Edad del estudiante, Ciudad del estudiante
# PROBLEMA QUE RESUELVE:
# Registrar estudiantes en un archivo de texto, validando que la edad sea un número entero.
# PARTE QUE PODRÍA PRODUCIR UN ERROR:
# Si el usuario escribe letras en la edad, Si ocurre un problema al escribir o leer el archivo.

try:
    archivo = input("Ingrese el nombre del archivo para registrar estudiantes (con extensión .txt): ")
    
    with open(archivo, "a", encoding="utf-8") as archivo_estudiantes:
        while True:
            nombre = input("Ingrese el nombre del estudiante (o 'salir' para terminar): ")
            if nombre.lower() == "salir":
                break
            edad_input = input("Ingrese la edad del estudiante: ")
            try:
                edad = int(edad_input)
            except ValueError:
                print("Error: La edad debe ser un número entero. Intente nuevamente.")
                continue
            ciudad = input("Ingrese la ciudad del estudiante: ")
            archivo_estudiantes.write(f"{nombre}, {edad}, {ciudad}\n")
    
    print("Registro de estudiantes guardado correctamente.")
except Exception as error:
    print(f"Ocurrió un error: {error}")