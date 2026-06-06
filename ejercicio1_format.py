#DATOS QUE USAREMOS 
#NOMBRE, EDAD, CUIUDAD 
# Después mostrar un mensaje usando format()

Nombre = input("Ingrese su nombre: ")
Edad = input("Ingrese su edad: ")
Ciudad = input("Ingrese su ciudad: ")

mensaje= "Hola {}! Tienes {} años y vives en {}.".format(Nombre, Edad, Ciudad)
print(mensaje)