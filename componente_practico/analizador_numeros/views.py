from django.shortcuts import render
from . import logica_funciones

# Create your views here.
lista = []
def mi_pagina(request):
    suma_lista = False
    promedio = False
    num_max = False
    num_min = False
    num_pares = False
    num_impar = False
    elevado_cuadrado = False
    elevado_cubo = False
    if request.method == 'POST':
        try:
            numero = request.POST.get('numeros')
            ac = request.POST.get('accion_boton')
            
            if ac == 'calcular':
                for i in numero.split(','):
                    lista.append(int(i))
            
                suma_lista = logica_funciones.suma_numeros(lista)
                promedio = logica_funciones.promedio_lista(suma_lista, lista)
                num_max = logica_funciones.numero_maximo(lista)
                num_min = logica_funciones.numero_minimo(lista)
                num_pares = logica_funciones.numeros_pares(lista)
                num_impar = logica_funciones.numeros_impares(lista)
                elevado_cuadrado = logica_funciones.numeros_cuadrados(lista)
                elevado_cubo = logica_funciones.numeros_cubos(lista)
            
            if ac == 'limpiar':
                lista.clear()
                return render(request, 'web_analizador_numeros.html', {'lista': lista})
            
        except ValueError:
            return render(request, 'web_analizador_numeros.html', {'mensaje_error': 'error de codigo, vuelva a intentar'})
            
    return render(request, 'web_analizador_numeros.html', {'lista': lista, 
                                                           'lista_suma': suma_lista, 
                                                           'promedio': promedio, 
                                                           'num_max': num_max, 
                                                           'num_min': num_min, 
                                                           'num_pares': num_pares,
                                                           'num_impar': num_impar,
                                                           'el_2': elevado_cuadrado,
                                                           'el_3': elevado_cubo})
