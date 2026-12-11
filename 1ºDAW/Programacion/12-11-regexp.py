import re

'''
Exercici d'expressions regulars.
Realitza una expressió regular que realitzi la validació d'una contrasenya amb les següents condicions:
1 - Ha de tenir al menys un caràcter especial.
2 - Els caràcters especials no poden estar consecutius en un nombre major a 2.
3 - Ha de tenir de 2 a 5 majúscules com a màxim.
4 - Els caràcters especials poden ser consecutius a les majúscules però només en el següen ordre:
Majúscula-Especial, no pot haver un caràcter especial seguit d'una majúscula.
5 - Ha de tenir entre 15 y 20 caràcters (inclosos).
6 - No pot tenir espais o símbols d'operacions matemàtiques com +, -, *, /...
'''

contraseña = r'^.[a-z0-9]{15,20}[A-Z]{2,5}[\\\|\@\#\~\¬\{\[\]\}\¸\ſ\€\¶\ŧ\←\↓\↓\→\→\ø\þ\æ\ß\ð\đ\đ\ŋ\ħ\ˀ\ˀ\ĸ\ŀ\«\»\¢\„\“\”\µ\•\·\.\!\"\·\$\%\&\(\)\=\?\¿\¨\;\:\_\'\¡\.\,\<\>]+[^\+\-\*\½\^\/]$'

contrasenas = [
  'hoLaCaracol.a881'
]

#correccion

regexpContr = r'^(?=.*[^\w ])(?!.*[\w ]{3,})(?=(.*[A-Z]){2})(?!(.*[A-Z]){6,})'
regexpContr += r'(?=.{15,20}$)(?!.[\+\-\*\/\%])(?!.*[^\w][A-Z])$'

contra = re.compile(regexpContr)

for contraseña in contrasenas:
    espacios = " " * ( 23 - len(contraseña))
    if contra.match(regexpContr):
        print(f'{contraseña}{espacios}| Contraseña valida')
    else:
        print(f'{contraseña}{espacios}| Contraseña no valida')