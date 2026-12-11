"""Ejercicio 3: trie de a..z, basado en 06_trie_resuelta.cpp.

Completar insertar, _bajar, buscar, empieza_por y _recoger, en ese orden.
Las palabras y consultas tienen longitud como máximo 100.
"""


class Nodo:
    def __init__(self):
        self.hijos = {}
        self.fin_de_palabra = False


class Trie:
    def __init__(self):
        self.raiz = Nodo()
        self._nodos = 1

    @staticmethod
    def _valida(cadena):
        return all('a' <= c <= 'z' for c in cadena)

    def nodos(self):
        return self._nodos

    # Define la inserción de una palabra en el trie sin duplicar caminos existentes.
    def insertar(self, palabra):
        """Conjunto: repetir una palabra no crea nodos ni duplicados.

        Se permite ''. Si contiene algo fuera de a..z, ValueError sin cambios.
        Tiempo O(len(palabra)); nodos nuevos como máximo O(len(palabra)).
        """
        # Tiempo: O(len(palabra)); memoria adicional O(len(palabra)) como máximo, por los nodos nuevos.
        # Si el camino ya existe, memoria adicional O(1). Alfabeto fijo de 26 letras.
        # Valida toda la palabra antes de crear nodos para evitar cambios parciales con una entrada inválida.
        if not self._valida(palabra):
            # Rechaza la palabra si contiene símbolos fuera de a-z.
            raise ValueError("Solo se admiten letras a..z")
        
        # Empieza el recorrido en la raíz, que representa el prefijo vacío.
        actual = self.raiz
        
        
        # Recorre las letras de la palabra en su orden original.
        for caracter in palabra:
            # Comprueba si falta el enlace correspondiente a la siguiente letra.
            if caracter not in actual.hijos:
                # Crea el nodo que representará el nuevo prefijo.
                nuevo = Nodo()
                # Guarda ese nodo como hijo del actual bajo la letra correspondiente.
                actual.hijos[caracter] = nuevo
                # Actualiza el número total de nodos del trie.
                self._nodos += 1
                
            # Avanza al nodo que representa el prefijo extendido con esta letra.
            actual = actual.hijos[caracter]
        
        # Marca el nodo final como palabra completa, aunque todos sus enlaces ya existieran.
        actual.fin_de_palabra = True
                
                

    # Define la búsqueda del nodo al que conduce una cadena, sin crear nuevos enlaces.
    def _bajar(self, cadena):
        """Nodo del prefijo o None. No insertar ni modificar nada. O(len(cadena))."""
        # Tiempo: O(len(cadena)); memoria adicional O(1).
        # Sigue un único camino sin crear nodos; alfabeto fijo de 26 letras.
        # Comprueba si la cadena contiene algún carácter que no está admitido.
        if not self._valida(cadena):
            # Devuelve None cuando la consulta es inválida.
            return None
        
        # Sitúa el recorrido en la raíz antes de consumir la primera letra.
        actual = self.raiz
        
        # Recorre los caracteres que deben formar el camino consultado.
        for caracter in cadena:
            # Comprueba si falta el hijo correspondiente al carácter actual.
            if caracter not in actual.hijos:
                # Devuelve None en cuanto el camino requerido deja de existir.
                return None
            
            # Avanza por el enlace de ese carácter hacia el siguiente prefijo.
            actual = actual.hijos[caracter]
        
        # Devuelve el nodo alcanzado; con cadena vacía devuelve la propia raíz.
        return actual

    # Define la consulta de si una palabra completa pertenece al trie.
    def buscar(self, palabra):
        """True solo si es una palabra insertada, no un mero prefijo. O(len(palabra))."""
        # Tiempo: O(len(palabra)); memoria adicional O(1).
        # Sigue un único camino sin crear nodos; alfabeto fijo de 26 letras.
        
        # Busca el nodo que corresponde a toda la palabra recibida.
        nodo_final = self._bajar(palabra)
        
        # Comprueba si el camino de la palabra no existe o la consulta es inválida.
        if nodo_final is None:
            # Devuelve False porque no se ha llegado a un nodo que pueda representar la palabra.
            return False
        
        # Comprueba si el nodo alcanzado está marcado como final de palabra.
        if nodo_final.fin_de_palabra:
            # Devuelve True porque existe la palabra completa, no solo su prefijo.
            return True
        # Entra cuando existe el camino pero no está marcado como palabra completa.
        else:
            # Devuelve False porque lo encontrado es únicamente un prefijo de otras palabras.
            return False

    # Define la consulta de si existe el camino de un prefijo en el trie.
    def empieza_por(self, prefijo):
        """True si existe ese camino. '' -> True, incluso en trie vacío. O(len(prefijo))."""
        # Tiempo: O(len(prefijo)); memoria adicional O(1).
        # Sigue un único camino sin crear nodos; alfabeto fijo de 26 letras.
        # Comprueba el caso especial del prefijo vacío.
        if prefijo == '':
            # Devuelve True porque el prefijo vacío corresponde a la raíz.
            return True
        
        # Comprueba si la referencia de la raíz es None.
        if self.raiz is None:
            # Devuelve True en esta rama tal como está escrita en esta implementación.
            return True
        
        # Busca el nodo al que conduce el prefijo recibido.
        nodo_final = self._bajar(prefijo)
        
        # Comprueba si el recorrido encontró un nodo para ese prefijo.
        if nodo_final is not None:
            # Devuelve True al existir el camino, aunque no sea final de una palabra.
            return True
        
        # Devuelve False cuando el prefijo consultado no tiene camino en el trie.
        return False

    def autocompletar(self, prefijo):
        """Dado: devuelve palabras únicas en orden alfabético; no modifica trie.

        Prefijo ausente/inválido -> []; '' -> todas las palabras.
        Completar su coste en RESPUESTAS, contando las cadenas de salida.
        """
        nodo = self._bajar(prefijo)
        salida = []
        if nodo is not None:
            camino = list(prefijo)
            self._recoger(nodo, camino, salida)
        return salida

    # Permite llamar a este auxiliar sin necesitar una instancia de Trie: no recibe self.
    @staticmethod
    # Define el recorrido del subárbol que añade a salida las palabras formadas en camino.
    def _recoger(nodo: Nodo, camino: list[str], salida: list[str]):
        """Preorden: camino es lista de letras; restaurarla antes de volver.

        Añadir una COPIA de la palabra si es terminal; recorrer hijos en orden.
        No ordenar la salida al final. Se puede usar sorted(nodo.hijos).
        """
        # Tiempo: O(n+s); memoria adicional O(n+len(camino)+s), incluidas las palabras añadidas.
        # n = nodos del subárbol recorrido; s = caracteres más número de palabras añadidas a salida.
        # len(camino) se refiere al prefijo recibido; n también acota la profundidad añadida.
        # Ordenar los hijos cuesta O(1) por nodo: hay como máximo 26 letras.
        
        # Comprueba si el prefijo acumulado hasta este nodo es una palabra completa.
        if nodo.fin_de_palabra:
            # Construye una cadena con las letras de camino y la añade a la salida como una palabra independiente.
            salida.append("".join(camino))
            
        # Recorre los hijos por letra en orden alfabético para generar directamente una salida ordenada.
        for letra, nodo_hijo in sorted(nodo.hijos.items()):
            # Comprueba que el enlace del hijo contiene realmente un nodo.
            if nodo_hijo is not None:
                # Añade la letra del enlace al camino antes de descender por él.
                camino.append(letra)
                # Recoge recursivamente las palabras de ese hijo con el camino ya extendido.
                Trie._recoger(nodo_hijo, camino, salida)
                # Retira la letra añadida para restaurar el camino antes de procesar el siguiente hermano.
                camino.pop()
        
                
        