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

#Ej 13
'''
Crea una funció que ordeni de menor a major tots els elements d’una llista. Haurà de ser capaç d’ordenar nombres y strings 
(cadenes de caràcters) emmagatzemats dins el contenidor. El sentit de l’ordre serà el següent:
En les primeres posicions de la llista es situaran els nombres de menor a major, després, aniran ordenats els elements de tipus “str”. 
A l’hora d'ordenar aquests elements ‘str’, les majúscules tenen precedent a les minúscules, però,
a diferència de la funció sort() de Python, si comparem una lletra majúscula que estigui situada en el abecedari després d’una lletra minúscula, 
aquesta hauria d’estar col·locada després de la minúscula. (per exemple, la ‘C’ vendría després de la ‘a’ però la A vendria col·locada abans de la ‘a’). 
En relació als elements ‘str’ també s’ha de tenir en compte que si dues cadenes comencen per la mateixa lletra,
s’haurà d’analitzar la segona i així fins a trobar una lletra diferent dins la cadena (la diferència pot ser també que tot i que tinguin la mateixa lletra, 
una estigui en majúscula i l’altra en minúscula).
'''

