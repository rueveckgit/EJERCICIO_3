#Creado por Danna Henao
#Creado el 14/08/25

#Determinar si un deporte es individual o en equipo.

nombre = input("Ingresa tu nombre: ")
print(f"Bienvenido a nuestro sistema {nombre}")
print("""A continuación escribe el nombre de un deporte
y te diremos si es individual o de equipo.
Ejemplos: fútbol, natación, tenis, baloncesto""")

deporte = input("Ingresa el deporte: ").lower() 
#.lower() sirve para que a la hora de el usuario ingresar una palabra todo se convierta en minusculas

individuales = ["ajedrez", "natación", "atletismo", "tenis", "boxeo", "ciclismo", "gimnasia"]

equipos = ["fútbol", "baloncesto", "voleibol", "béisbol", "rugby", "hockey"]

if deporte in individuales:
    print(f"El deporte {deporte} es INDIVIDUAL.")
elif deporte in equipos:
    print(f"El deporte {deporte} es de EQUIPO.")
else:
    print(f"El deporte {deporte} no está en nuestra base de datos.")

# in sirve para detectar si un elemento esta dentro de una lista de elementos