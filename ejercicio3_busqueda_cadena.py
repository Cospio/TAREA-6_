#Datos que usaremos 
#mostrar la posición donde aparece una palabra usando find() ,
#mostrar cuántas veces aparece una letra usando count() ,
#indicar si la frase empieza con una palabra usando startswith() ,
#indicar si termina con una palabra usando endswith() .

frase = input("Ingrese una frase: ")
palabra = input("Ingrese una palabra para buscar su posición: ")
letra = input("Ingrese una letra para contar su aparición: ")

# Mostrar la posición donde aparece una palabra
posicion = frase.find(palabra)
print(f"La palabra '{palabra}' aparece en la posición: {posicion}")

# Mostrar cuántas veces aparece una letra
conteo = frase.count(letra)
print(f"La letra '{letra}' aparece {conteo} veces.")

# Indicar si la frase empieza con una palabra
empieza = frase.startswith("Python")
print(f"La frase empieza con '{Python}': {empieza}")

# Indicar si la frase termina con una palabra
termina = frase.endswith("todos")
print(f"La frase termina con '{todos}': {termina}")