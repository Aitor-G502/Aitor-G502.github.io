import re


# Ejercicio 1 validar contraseña
regexpContr1 = r'^.*[A-Z]{1,}.*$'
regexpContr2 = r'^.{8,16}$'

patroncontr1 = re.compile(regexpContr1)
patroncontr2 = re.compile(regexpContr2)

contra = input("Itroduce tu contraseña de entre 8-16 caracteres y 1 mayuscula minimo: ")


if patroncontr1.match(contra) and patroncontr2.match(contra):
    print("Tu contraseña es valida")
else:
    print("Tu contraseña no contiene los patrones necesarios")

# Ejercicio 2 validar numero de telefono con patrones validos: 
# nnn.nn.nn.nn o nnn-nnn-nnn

regexpNumtel = r'^(\d{3}\.\d{2}\.\d{2}\.\d{2}\.)|(\d{3}\-\d{3}\-\d{3}\-)$'
