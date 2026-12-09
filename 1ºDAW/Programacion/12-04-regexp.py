import re

'''
Creau una expressió regular que comprovi que una contrasenya té de 2 a 3 caràcters corresponents a majúscules de l'abecedari inglès,
una longitud de entre 10 i 25 caràcters, al menus 1 caràcter especial de tipus \|@#~€¬!"$%&&/()=?¿^[]}{} i a més tant les majúscules
com els caràcters especials no poden ser consecutius entre tipus iguals, però sí consecutius entre tipus diferents, és a dir.
No podeu tenir majúscules consecutives o caràcters especials consecutius però si que podeu tenir caràcters especials
y majúscules consecutius.
'''

contralong = r'^.{10,25}$'
contramayus = r'^.*[A-Z]{2,3}.*$'
contraesp = r'\|@#~€¬!"$%&&/()=?¿^[]}{}|{1,}'

patroncontra1 = re.compile(contralong)
patroncontra2 = re.compile(contramayus)
patroncontra3 = re.compile(contraesp)

contraseña = input("Introduce una contraseña de entre 10 y 25 caracteres con dos mayusculas y minimo un caracter especial")

if patroncontra1.match(contraseña) and patroncontra2.match(contraseña) and patroncontra3.match(contraseña):
    print("Tu contraseña es valida")
else:
    print("Tu contraseña no contiene los patrones necesarios")