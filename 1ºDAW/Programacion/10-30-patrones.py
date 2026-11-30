'''
    1 2 2 2 2 2 2 2 2 2 2 1
    1 2 3 3 3 3 3 3 3 3 2 1
    1 2 3 4 4 4 4 4 4 3 2 1
    1 2 3 4 palabra 4 3 2 1
    1 2 3 4 4 4 4 4 4 3 2 1
    1 2 3 3 3 3 3 3 3 3 2 1
    1 2 2 2 2 2 2 2 2 2 2 1


'''

numero = int(input("Introduce un numero entero: "))
palabra = input("Introduce una palabra: ")

ancho = 2 * numero - 2 + len(palabra)
fila = 1

while fila <= 2 * numero - 1:
    
    if fila <= numero:
        i = fila
    else:
        i = 2 * numero - fila
    linea = " "
    n = 1
    while n <= i:
        linea = linea + str(n) + " "
        n += 1
    if i == numero:
        linea = linea + palabra + " "
    else:
        n = 1
        while n <= ancho - 2 * i:
            linea = linea + str(i + 1) + " "
            n += 1
    n = i
    while n >= 1:
        linea = linea + str(n) + " "
        n -= 1

    print(linea)
    fila += 1

