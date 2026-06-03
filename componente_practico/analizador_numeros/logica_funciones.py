def suma_numeros(lista_numeros):
    return sum(lista_numeros)

def promedio_lista(suma, lista_numeros):
    prom = suma/len(lista_numeros)
    return f'{prom:.2f}'

def numero_maximo(lista_numeros):
    return max(lista_numeros)

def numero_minimo(lista_numeros):
    return min(lista_numeros)

def numeros_pares(lista_numeros):
    return list(filter((lambda x: x%2 == 0), lista_numeros))

def numeros_impares(lista_numeros):
    return list(filter((lambda x: x%2 != 0), lista_numeros))

def numeros_cuadrados(lista_numeros):
    return list(map((lambda x: x**2), lista_numeros))

def numeros_cubos(lista_numeros):
    return list(map((lambda x: x**3), lista_numeros))
