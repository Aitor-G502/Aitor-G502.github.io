import re

'''
Crea una expressió regular que validi un email (simplificat) amb les següents condicions.
L'usuari (nom d'usuari) de l'email pot tenir fins a 20 caràcters i només pot utilitzar els caràcters especials - y _ a més de
tots els caràcters de l'abecedari inglès. Atenció, caràcters con la ñ o lletres amb accents no estan permesos.
El domini (contingut de l'adreça després de @) només pot contenir el caràcter - (especial) per separar un nom compost de domini.
però no pot estar al final o al principi d'aquest nom i no pot ser doble.
Per exemple ...@janders-janders.com és permès, pero ...@janders-.com o ...@janders--janders.com no ho estaria.
'''

email = r'^(?=.*[a-z][A-Z]{1,20}.*)(?=[\-\_\@\.])[^ñçáéíóúàèìòùÑÇÁÈÌÒÙÁÉÍÓÚ]\-{1}$'

patronemail = re.compile(email)

introemail = input("Introduce tu email: ")

if patronemail.match(introemail):
    print("Tu email es correcto")
else:
    print("Tu email no es correcto")


# correccion

regexEmail = r'^[a-zA-Z_\-]{1,20}@'
regexEmail += r'([a-z]+(-[a-z]+)*\.)+[a-z]+$'