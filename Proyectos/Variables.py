#Esto es un comentario de una sola línea
"""Esto es un comentario de
varias líneas"""

#Inicializando variables
nombre="Britanny Archila Afanador"
edad=14
estado=True
nota=5.0

#Mostrar el contenido de las variables print()
print(nombre)
print(edad)
print(estado)
print(nota)

#Qué tipo de dato contiene cada variable.
print(type(nombre))
print(type(edad))
print(type(estado))
print(type(nota))

#Vamos a utilizar la función Input para recoger datos por medio del teclado.
nombre=input("¿Cómo te llamas?")
edad=input("Qué edad tienes?")
estado=input("¿En qué estado te encuentras?")
nota=input("¿Cuál es tu nota?")

#Para visualizar qué guardamos en las variables anteriores
print("Hola,",nombre,"un gusto conocerte")
print("Tu edad es:",edad)
print("Tu estado es:",estado)
print("Tu nota es:",nota)
