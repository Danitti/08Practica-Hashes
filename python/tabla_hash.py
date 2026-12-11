"""Ejercicio 1: nuestro diccionario de cadenas a enteros, con encadenamiento."""


# Define el cálculo de la cubeta de una cadena mediante la regla de Horner.
def hash_cadena(clave, m):
    """Horner: h=0; por letra h=(31*h+valor)%m; a=1,...,z=26.

    '' -> 0. m positivo; clave solo a..z. Tiempo O(len(clave)), espacio O(1).
    No usar hash() de Python. La validación ya está dada.
    """
    # Tiempo: O(len(clave)); memoria adicional O(1). m es el número de cubetas recibido.
    # La validación y Horner recorren caracteres; aritmética de índices O(1).
    # Comprueba que el número de cubetas sea positivo antes de calcular módulos.
    if m <= 0:
        # Rechaza un número de cubetas que no permite construir una tabla válida.
        raise ValueError('m debe ser positivo')
    # Comprueba que todos los caracteres estén entre a y z.
    if not all('a' <= c <= 'z' for c in clave):
        # Rechaza la clave si contiene algún carácter fuera del alfabeto admitido.
        raise ValueError('Solo letras a..z')
    
    # Inicializa a cero el acumulador del hash; una cadena vacía conservará este resultado.
    resultado = 0
    # Procesa los caracteres de la clave de izquierda a derecha.
    for caracter in clave:
        # Convierte la letra en un valor de 1 a 26 usando su código de carácter.
        valor = ord(caracter) - ord('a') +1 
        # Incorpora la letra con base 31 y reduce módulo m para mantener un índice de cubeta válido.
        resultado = (31*resultado + valor) % m
    
    # Devuelve la cubeta calculada, un entero entre 0 y m-1.
    return resultado


class TablaHash:
    def __init__(self, m=7):
        if m <= 0:
            raise ValueError('m debe ser positivo')
        self._cubetas = [[] for _ in range(m)]
        self._tamano = 0

    # Define la inserción de una clave o la actualización de su valor si ya existe.
    def guardar(self, clave, valor):
        """Insertar o actualizar el entero asociado. No duplicar claves.

        Colisión: comparar la clave real dentro de la cubeta.
        No usar dict/set ni cambiar m. Coste: ver comentario junto a la función; depende de la longitud de su cubeta.
        """
        # Tiempo: O(len(clave)+b), comparando claves en O(1); memoria adicional O(1).
        # b = número de elementos de la cubeta de clave; en el peor caso, self._tamano.
        # Con buena distribución, la longitud media es self._tamano/len(self._cubetas).
        # Contando caracteres de las comparaciones: peor O(len(clave)*(1+b)); append amortizado.
        
        # Calcula la cubeta de la clave usando el número actual de cubetas.
        hash_clave = hash_cadena(clave, len(self._cubetas))

        # Comprueba si la casilla de esa cubeta contiene None.
        if self._cubetas[hash_clave] is None:
            # Si contiene None, crea allí una lista con el primer par clave-valor.
            self._cubetas[hash_clave] = [(clave, valor)]
            # Cuenta esa clave como una entrada nueva de la tabla.
            self._tamano +=1
            # Termina después de insertar mediante la rama anterior.
            return
            
        # Recorre los pares de la cubeta y obtiene también su posición dentro de la lista.
        for i, tupla_contenida in enumerate(self._cubetas[hash_clave]):
            # Separa la clave almacenada e ignora su valor anterior mediante el nombre _.
            clave_existente, _ = tupla_contenida
            # Compara la clave recibida con la clave real del par, no solo con su hash.
            if clave == clave_existente:
                # Sustituye el par en su misma posición para actualizar el valor sin duplicar la clave.
                self._cubetas[hash_clave][i] = (clave, valor)
                # Termina después de actualizar, sin incrementar el número de entradas.
                return
        
        # Añade un nuevo par al final de la cubeta si no se encontró la clave.
        self._cubetas[hash_clave].append((clave, valor))
        # Incrementa el tamaño porque esta última inserción sí añadió una clave distinta.
        self._tamano += 1
            
        
        
        

    # Define la consulta del valor de una clave sin modificar la tabla.
    def obtener(self, clave):
        """Entero asociado o None si falta; 0 es un valor válido.

        No insertar al consultar. Coste: ver comentario junto a la función; depende de la longitud de su cubeta.
        """
        # Tiempo: O(len(clave)+b), comparando claves en O(1); memoria adicional O(1).
        # b = número de elementos de la cubeta de clave; en el peor caso, self._tamano.
        # Con buena distribución, la longitud media es self._tamano/len(self._cubetas).
        # Contando caracteres de las comparaciones: peor O(len(clave)*(1+b)); append amortizado.
        # Calcula qué cubeta debe contener la clave buscada.
        hash_clave = hash_cadena(clave, len(self._cubetas))
        
        # Comprueba si esa casilla contiene None en lugar de una lista de pares.
        if self._cubetas[hash_clave] is None:
            # Devuelve None para indicar que la clave no aparece en esa casilla vacía.
            return None
        
        # Recorre los pares almacenados en la cubeta correspondiente.
        for clave_existente, valor_existente in self._cubetas[hash_clave]:
            # Comprueba la igualdad entre la clave guardada y la clave buscada.
            if clave_existente == clave:
                # Devuelve el valor asociado a la coincidencia; también puede ser el entero 0.
                return valor_existente
            
        # Devuelve None si terminó el recorrido sin encontrar la clave.
        return None

    def borrar(self, clave):
        """Dado como ejemplo: quitar solo la clave, sin romper la cadena."""
        cubeta = self._cubetas[hash_cadena(clave, len(self._cubetas))]
        for i, (actual, _) in enumerate(cubeta):
            if actual == clave:
                cubeta.pop(i)
                self._tamano -= 1
                return True
        return False

    def tamano(self):
        return self._tamano

    def factor_carga(self):
        return self._tamano / len(self._cubetas)

    def cubetas(self):
        """Copia para inspección, O(m+D). No usar dentro de guardar/obtener."""
        return [cubeta.copy() for cubeta in self._cubetas]
