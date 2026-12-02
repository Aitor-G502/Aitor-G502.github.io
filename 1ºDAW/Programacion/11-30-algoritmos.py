# 1er exercici del dia 30-11-2026 (a classe o a casa si no s'ha assistit a les sessions d'avui)
# dissenya un algoritme de cerca amb la menor complexitat possible però tenint en compte que els elements d'una
# llista no estan ordenats amb cap tipus de lògica.
lista = [1, 2, 2, 4, 7, 11, 12, 20, 25, 34, 50]
lista2 = [1, 58, 7, 88, 65, 23, 2, 4, 78, 1, 3]

index = lista2
index2 = 0
element = int(input("Introduce un numero entero: "))
while index2 < len(lista2):
    if element != lista2[index2]:
        print(f'{element} no esta el la lista {lista2} en el indice {index2}')
        
    else:
        print(f'{element} esta en la lista {lista2} en el indice {index2}')
        break
    index2 += 1
# 2n exercici del dia 30-11-2026 (a classe o a casa si no s'ha assistit a les sessions d'avui)
# Reescriu l'algoritme de cerca dicotòmica de forma recursiva, dona-li el nom de dico_recurs a la funció.

lista = [1, 2, 2, 4, 7, 11, 12, 20, 25, 34, 50]


# El algoritmo de manera NO recursiva:
indFin = len(lista) - 1
indPrinc = 0
indmitad = indFin // 2
elemABusc = int(input('Introduce un entero a buscar en la lista ordenada: '))
while indFin - indPrinc > 1:
    if lista[indmitad] == elemABusc:
        print(f'El elemento {elemABusc} se encuentra en el índice {indmitad} de {lista}.')
        break
    elif elemABusc > lista[indmitad]:
        indPrinc = indmitad
    else:
        indFin = indmitad
    indmitad = indPrinc + (indFin - indmitad)//2
else:
    if lista[indFin] == elemABusc:
        print(f'El elemento {elemABusc} se encuentra en el índice {indFin} de {lista}.')
    elif lista[indPrinc] == elemABusc:
        print(f'El elemento {elemABusc} se encuentra en el índice {indPrinc} de {lista}.')
    else:
        print(f'El elemento {elemABusc} no se encuentra en la {lista}.')


