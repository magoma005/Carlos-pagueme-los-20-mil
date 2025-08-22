persona = "Carlos"
argumento = "vease Star Wars"
print(persona + " " + argumento)

#Concatenación simple (el de arriba).

#Repetición de Texto.
cancion = "Los pollitos dicen PIO PIO PIO"
print(cancion * 100)


#Indexación.

palabra = "Si te he fallado te pido perdon de la unica forma que se"

print(palabra [0] + palabra [1])
print(palabra [2] + palabra [3]+ palabra [4])
print(palabra [5] + palabra [6] + palabra [7])
print(palabra [6]+ palabra [15] + palabra [11]+ palabra [13])


#Saludo personalizado, transformacion de texto, eliminar espacios extra, contar caracteres

saludo = "hola amigos como estan?, que introduccion epica no? EPICA EPICA EPICA de glorias"
print(saludo.upper())
print(saludo.title())
print(saludo.lower())
print(saludo.__len__())
print(saludo.replace("a", "o"))
print(saludo.replace("hola", "chao"))
print(saludo.replace("EPICA", "TENGO SUEÑO"))
print(saludo.strip("hola amigos como estan?,"))
print (saludo)
