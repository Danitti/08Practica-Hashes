"""Ejercicio 2: frecuencias y primera palabra no repetida con dict."""


# Define el recuento de apariciones de las palabras de entrada.
def frecuencias(palabras):
    """Lista de palabras -> dict palabra: número de apariciones.

    No modificar la lista. Vacía -> {}. Se reciben palabras ya normalizadas.
    No usar Counter, list.count ni ordenar para contar.
    Tiempo esperado O(len(palabras)); espacio proporcional a las palabras distintas. Explicar el peor caso en RESPUESTAS.
    """
    # Tiempo: O(len(palabras)) esperado; peor O(len(palabras)²) por colisiones.
    # Memoria adicional: O(len(diccionario_conteo)), una entrada por palabra distinta.
    # Modelo de palabras de tamaño acotado; si crecen, contar también los caracteres procesados.
    
    # Crea el diccionario que asociará cada palabra con su número de apariciones.
    diccionario_conteo = {}
    
    # Comprueba si la lista recibida está vacía.
    if palabras == []:
        # Devuelve un diccionario vacío cuando no hay palabras que contar.
        return {}
    
    # Lee cada aparición de palabra, incluidas las repeticiones.
    for palabra in palabras:
        # Comprueba si es la primera vez que se encuentra esa palabra.
        if palabra not in diccionario_conteo:
            # Crea su contador con valor cero antes de sumar la aparición actual.
            diccionario_conteo[palabra] = 0
        # Incrementa el contador de la palabra que se está procesando.
        diccionario_conteo[palabra] += 1
    
    # Devuelve el diccionario de frecuencias completo.
    return diccionario_conteo
    
    


# Define la búsqueda de la primera palabra de entrada que aparece exactamente una vez.
def primera_unica(palabras):
    """Primera palabra de la ENTRADA que aparece exactamente una vez.

    Devuelve None si no hay ninguna. Usar frecuencias y recorrer la entrada.
    No depender del orden de las claves del diccionario; no modificar datos.
    Tiempo esperado O(len(palabras)); espacio proporcional a las palabras distintas.
    """
    # Tiempo: O(len(palabras)) esperado; peor O(len(palabras)²) por colisiones.
    # Memoria adicional: O(len(diccionario_conteo)), una entrada por palabra distinta.
    # Modelo de palabras de tamaño acotado; si crecen, contar también los caracteres procesados.
    
    # Comprueba si no se ha recibido ninguna palabra.
    if palabras == []:
        # Devuelve None porque una entrada vacía no puede contener una palabra única.
        return None
    
    # Calcula una vez las frecuencias de todas las palabras.
    diccionario_conteo = frecuencias(palabras)
    
    # Recorre otra vez la entrada en su orden original para identificar la primera candidata.
    for palabra in palabras:
        # Consulta si esa palabra tiene una única aparición en todo el texto.
        if diccionario_conteo[palabra] == 1:
            # Devuelve inmediatamente esa primera palabra no repetida.
            return palabra
    
    # Devuelve None si ninguna palabra tiene frecuencia uno.
    return None



