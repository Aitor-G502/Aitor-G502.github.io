#Ha explicado mas sobre las funciones
#Método para el algoritmo de ordenación merge_sort (quick-sort)
'''[38,27,43,3,9,82,10]'''
def merge_sort_rec(lista:list)->None:
    if len(lista) > 1:
        mitad = len(lista)//2
        mitIzq = lista[:mitad] # = [38, 27, 43]
        mitDer = lista[mitad:] # = [3, 9, 82, 10]
        merge_sort_rec(mitIzq)
        merge_sort_rec(mitDer)
        i = 0 # índice para la mitad izquierda.
        d = 0 # índice para la mitad derecha.
        x = 0 # índiced para la lista combinada completa mitIzq + mitDer
        while i < len(mitIzq) and d < len(mitDer):
            if mitIzq[i] < mitDer[d]:
                lista[x] = mitIzq[i]
                i += 1
            else:
                lista[x] = mitDer[d]
                d += 1
            x += 1
   
        while i < len(mitIzq): # No entramos ya que i = 3 = len(mitIzq)
            lista[x] = mitIzq[i]
            i += 1
            x += 1
       
        while d < len(mitDer): # Entramos, ya que d = 3 < len(mitDer) = 4
            lista[x] = mitDer[d]
            d += 1
            x += 1
    else:
        pass