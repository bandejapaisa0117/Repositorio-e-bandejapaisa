#Esto es un comentario de una sola linea
"""esto es un comentario de
varias lineas"""

#iniciando varable
nombre="nombre de estudiante"
edad=58
estado=True
nota=5.0

#mostrar el contenido de las variables print()
print(nombre)
print(edad)
print(estado)
print(nota)

#Que tipo de dato contiene cada variable.
print(type(nombre))
print(type(edad))
print(type(estado))
print(type(nota))

#vamos a utilizar la función input para recojer datos por medio del teclado.
nombre=input("¿como te llmas? ")
edad=input("¿que edad tienes? ")
estado=input("¿en que estado te encuentras? ")
nota=input("cual es tu nota? ")

#para visualizar que guardamos en las variales anteriores
print("Hola,",nombre,"un gusto conocerte")
print("tu edad es:",edad)
print("tu estaddo es:",estado)
print("tu nota es:",nota)