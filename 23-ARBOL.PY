import collections

# ==============================================================================
# 1. ESTRUCTURA DE DATOS Y CONSTRUCCIÓN DEL ÁRBOL
# ==============================================================================

class NodoCriatura:
    """Representa un nodo en el Árbol Binario de Búsqueda."""
    def __init__(self, nombre, derrotado_por, descripcion="Criatura mítica.", capturado_por=None):
        self.nombre = nombre
        self.derrotado_por = derrotado_por
        self.descripcion = descripcion    # Punto b
        self.capturado_por = capturado_por # Punto g
        self.izquierdo = None
        self.derecho = None

def insertar_nodo(raiz, nombre, derrotado_por, descripcion="", capturado_por=None):
    """Inserta un nuevo nodo en el ABB, ordenado por nombre."""
    if raiz is None:
        return NodoCriatura(nombre, derrotado_por, descripcion, capturado_por)
    
    if nombre < raiz.nombre:
        raiz.izquierdo = insertar_nodo(raiz.izquierdo, nombre, derrotado_por, descripcion, capturado_por)
    elif nombre > raiz.nombre:
        raiz.derecho = insertar_nodo(raiz.derecho, nombre, derrotado_por, descripcion, capturado_por)
    
    return raiz

def construir_arbol():
    """Construye el ABB con los datos de la tabla."""
    datos_criaturas = [
        ("Ceto", "-"), ("Tifón", "Zeus"), ("Equidna", "Argos Panoptes"), ("Dino", "-"),
        ("Pefredo", "-"), ("Enio", "-"), ("Escila", "-"), ("Caribdis", "-"), 
        ("Euríale", "-"), ("Esteno", "-"), ("Medusa", "Perseo"), ("Ladón", "Heracles"),
        ("Águila del Cáucaso", "-"), ("Quimera", "Belerofonte"), ("Hidra de Lerna", "Heracles"), 
        ("León de Nemea", "Heracles"), ("Esfinge", "Edipo"), ("Dragón de la Cólquida", "-"),
        ("Cerbero", "-"), ("Cerda de Cromión", "Teseo"), ("Ortro", "Heracles"), 
        ("Toro de Creta", "Teseo"), ("Jabalí de Calidón", "Atalanta"), ("Carcinos", "-"),
        ("Gerión", "Heracles"), ("Cloto", "-"), ("Láquesis", "-"), ("Átropos", "-"),
        ("Minotauro de Creta", "Teseo"), ("Harpías", "-"), ("Argos Panoptes", "Hermes"),
        ("Aves del Estínfalo", "-"), ("Talos", "Medea"), ("Sirenas", "-"), 
        ("Pitón", "Apolo"), ("Cierva de Cerinea", "-"), ("Basilisco", "-"), 
        ("Jabalí de Erimanto", "-")
    ]
    
    raiz = None
    descripciones = { # Breves descripciones para el punto b
        "Tifón": "El monstruo más temido, padre de muchas otras criaturas.",
        "Medusa": "Una Gorgona que convertía a quien la miraba en piedra.",
        "León de Nemea": "Bestia con piel impenetrable, primer trabajo de Heracles.",
        "Cerbero": "El perro guardián de tres cabezas del Hades.",
        "Talos": "Un autómata gigante de bronce que custodiaba Creta."
    }

    for nombre, derrotado in datos_criaturas:
        desc = descripciones.get(nombre, "Criatura mítica de la antigua Grecia.")
        raiz = insertar_nodo(raiz, nombre, derrotado, desc)
        
    return raiz

# ==============================================================================
# 2. FUNCIONES DE BARRIDO, BÚSQUEDA Y MANIPULACIÓN
# ==============================================================================

def buscar_nodo_exacto(raiz, nombre_buscado):
    """Busca un nodo por nombre en el ABB."""
    if raiz is None or raiz.nombre == nombre_buscado:
        return raiz
    if nombre_buscado < raiz.nombre:
        return buscar_nodo_exacto(raiz.izquierdo, nombre_buscado)
    else:
        return buscar_nodo_exacto(raiz.derecho, nombre_buscado)

def barrido_inorden_derrotados(raiz):
    """a. Realiza un barrido inorden (criatura y derrotador)."""
    if raiz is not None:
        barrido_inorden_derrotados(raiz.izquierdo)
        derrotado = raiz.derrotado_por if raiz.derrotado_por != "-" else "Nadie (o desconocido)"
        print(f"  - {raiz.nombre}: Derrotado por {derrotado}")
        barrido_inorden_derrotados(raiz.derecho)

def obtener_sucesor(nodo):
    """Función auxiliar para la eliminación: encuentra el sucesor inorden."""
    nodo_actual = nodo.derecho
    while nodo_actual.izquierdo is not None:
        nodo_actual = nodo_actual.izquierdo
    return nodo_actual

def eliminar_nodo(raiz, nombre_eliminar):
    """j. Elimina un nodo del ABB."""
    if raiz is None:
        return raiz

    if nombre_eliminar < raiz.nombre:
        raiz.izquierdo = eliminar_nodo(raiz.izquierdo, nombre_eliminar)
    elif nombre_eliminar > raiz.nombre:
        raiz.derecho = eliminar_nodo(raiz.derecho, nombre_eliminar)
    else:
        # Caso 1: 0 o 1 hijo
        if raiz.izquierdo is None:
            return raiz.derecho
        elif raiz.derecho is None:
            return raiz.izquierdo
        
        # Caso 2: 2 hijos (reemplazar con el sucesor inorden)
        sucesor = obtener_sucesor(raiz)
        
        # Copiar datos del sucesor al nodo actual
        raiz.nombre = sucesor.nombre
        raiz.derrotado_por = sucesor.derrotado_por
        raiz.descripcion = sucesor.descripcion
        raiz.capturado_por = sucesor.capturado_por
        
        # Eliminar el sucesor (que ahora es el nodo_actual del sub-árbol derecho)
        raiz.derecho = eliminar_nodo(raiz.derecho, sucesor.nombre)
        
    return raiz

def barrido_por_nivel(raiz):
    """m. Realiza un listado por nivel del árbol (BFS)."""
    if raiz is None:
        return []
    
    cola = collections.deque([raiz])
    nombres = []
    
    while cola:
        nodo = cola.popleft()
        nombres.append(nodo.nombre)
        
        if nodo.izquierdo:
            cola.append(nodo.izquierdo)
        if nodo.derecho:
            cola.append(nodo.derecho)
            
    return nombres

# ==============================================================================
# 3. IMPLEMENTACIÓN DE ACTIVIDADES
# ==============================================================================

def listar_inorden_criaturas(raiz):
    """a. Muestra el listado inorden."""
    print("\n--- a. Listado Inorden (Criatura y Derrotador) ---")
    barrido_inorden_derrotados(raiz)
    print("-" * 50)

def mostrar_info_criatura(raiz, nombre):
    """c. Muestra toda la información de un nodo específico."""
    nodo = buscar_nodo_exacto(raiz, nombre)
    print(f"\n--- c. Información de la Criatura {nombre} ---")
    if nodo:
        print(f"  Nombre: {nodo.nombre}")
        print(f"  Descripción: {nodo.descripcion}")
        print(f"  Derrotado por: {nodo.derrotado_por if nodo.derrotado_por != '-' else 'Nadie'}")
        print(f"  Capturado por: {nodo.capturado_por if nodo.capturado_por else 'Nadie'}")
    else:
        print(f"Criatura '{nombre}' no encontrada.")
    print("-" * 50)

def determinar_top_derrotadores(raiz):
    """d. Determina el Top 3 de héroes/dioses que más derrotaron."""
    contador = {}
    def procesar(raiz):
        if raiz is not None:
            procesar(raiz.izquierdo)
            if raiz.derrotado_por != '-':
                heroe = raiz.derrotado_por
                contador[heroe] = contador.get(heroe, 0) + 1
            procesar(raiz.derecho)
    
    procesar(raiz)
    top_derrotadores = sorted(contador.items(), key=lambda item: item[1], reverse=True)[:3]
    
    print("\n--- d. Top 3 Héroes/Dioses con Más Derrotas ---")
    for i, (heroe, cantidad) in enumerate(top_derrotadores):
        print(f"  {i+1}. {heroe}: {cantidad} criaturas")
    print("-" * 50)

def listar_derrotados_por(raiz, nombre_derrotador):
    """e. Lista las criaturas derrotadas por un héroe/dios específico."""
    criaturas = []
    def procesar(raiz):
        if raiz is not None:
            procesar(raiz.izquierdo)
            if raiz.derrotado_por == nombre_derrotador:
                criaturas.append(raiz.nombre)
            procesar(raiz.derecho)
    procesar(raiz)
    
    print(f"\n--- e. Criaturas Derrotadas por {nombre_derrotador} ---")
    if criaturas:
        print(f"  Criaturas: {', '.join(criaturas)}")
    else:
        print(f"  {nombre_derrotador} no derrotó a ninguna criatura conocida en el árbol.")
    print("-" * 50)

def listar_no_derrotadas(raiz):
    """f. Lista las criaturas que no han sido derrotadas."""
    criaturas = []
    def procesar(raiz):
        if raiz is not None:
            procesar(raiz.izquierdo)
            if raiz.derrotado_por == "-":
                criaturas.append(raiz.nombre)
            procesar(raiz.derecho)
    procesar(raiz)
    
    print("\n--- f. Criaturas que No Han Sido Derrotadas ---")
    print(f"  Criaturas: {', '.join(criaturas)}")
    print("-" * 50)

def modificar_captura(raiz, lista_criaturas, capturador):
    """h. Modifica el campo 'capturado_por' para una lista de criaturas."""
    modificados = []
    for nombre in lista_criaturas:
        nodo = buscar_nodo_exacto(raiz, nombre)
        if nodo:
            nodo.capturado_por = capturador
            modificados.append(nombre)
            
    print(f"\n--- h. Modificación de Captura ---")
    print(f"  Se actualizaron {len(modificados)} nodos indicando que fueron capturados por {capturador}.")
    print("-" * 50)

def buscar_por_coincidencia(raiz, subcadena):
    """i. Realiza un barrido y lista los nodos cuyo nombre coincide parcialmente."""
    resultados = []
    subcadena_baja = subcadena.lower()
    
    def procesar(raiz):
        if raiz is not None:
            procesar(raiz.izquierdo)
            if subcadena_baja in raiz.nombre.lower():
                resultados.append(raiz.nombre)
            procesar(raiz.derecho)
    procesar(raiz)
    
    print(f"\n--- i. Búsqueda por Coincidencia ('{subcadena}') ---")
    if resultados:
        print(f"  Coincidencias: {', '.join(resultados)}")
    else:
        print("  No se encontraron coincidencias.")
    print("-" * 50)

def modificar_derrota_criatura(raiz, nombre, nuevo_derrotador):
    """k. Modifica el derrotador de una criatura."""
    nodo = buscar_nodo_exacto(raiz, nombre)
    if nodo:
        nodo.derrotado_por = nuevo_derrotador
        print(f"\n--- k. Modificación de Derrota ---")
        print(f"  Derrotador de '{nombre}' modificado a '{nuevo_derrotador}'.")
    else:
        print(f"\n--- k. Modificación de Derrota ---")
        print(f"  Criatura '{nombre}' no encontrada.")
    print("-" * 50)

def modificar_nombre_criatura(raiz, nombre_viejo, nombre_nuevo):
    """l. Modifica el nombre de una criatura. Requiere re-inserción en el ABB."""
    nodo_viejo = buscar_nodo_exacto(raiz, nombre_viejo)
    if nodo_viejo:
        # 1. Copiar los datos del nodo a un nuevo nodo con el nombre modificado
        derrotado = nodo_viejo.derrotado_por
        descripcion = nodo_viejo.descripcion
        capturado = nodo_viejo.capturado_por
        
        # 2. Eliminar el nodo viejo (por su nombre)
        raiz = eliminar_nodo(raiz, nombre_viejo)
        
        # 3. Insertar el nuevo nodo (con el nuevo nombre)
        raiz = insertar_nodo(raiz, nombre_nuevo, derrotado, descripcion, capturado)

        print(f"\n--- l. Modificación de Nombre ---")
        print(f"  Nombre '{nombre_viejo}' modificado a '{nombre_nuevo}' y re-insertado en el ABB.")
    else:
        print(f"\n--- l. Modificación de Nombre ---")
        print(f"  Criatura '{nombre_viejo}' no encontrada.")
        
    return raiz

def listar_capturadas_por(raiz, nombre_capturador):
    """n. Muestra las criaturas cuyo campo 'capturado_por' coincide con el nombre dado."""
    criaturas = []
    def procesar(raiz):
        if raiz is not None:
            procesar(raiz.izquierdo)
            if raiz.capturado_por == nombre_capturador:
                criaturas.append(raiz.nombre)
            procesar(raiz.derecho)
    procesar(raiz)
    
    print(f"\n--- n. Criaturas Capturadas por {nombre_capturador} ---")
    if criaturas:
        print(f"  Criaturas: {', '.join(criaturas)}")
    else:
        print(f"  {nombre_capturador} no capturó a ninguna criatura conocida en el árbol.")
    print("-" * 50)


# ==============================================================================
# 4. EJECUCIÓN DE LAS ACTIVIDADES
# ==============================================================================

if __name__ == '__main__':
    raiz_criaturas = construir_arbol()
    
    print("==================================================")
    print("  EJECUCIÓN: ÁRBOL DE CRIATURAS MÍTICAS           ")
    print("==================================================")

    # a. listado inorden de las criaturas y quienes la derrotaron
    listar_inorden_criaturas(raiz_criaturas)
    
    # c. mostrar toda la información de la criatura Talos
    mostrar_info_criatura(raiz_criaturas, "Talos")
    
    # d. determinar los 3 héroes o dioses que derrotaron mayor cantidad de criaturas
    determinar_top_derrotadores(raiz_criaturas)
    
    # e. listar las criaturas derrotadas por Heracles
    listar_derrotados_por(raiz_criaturas, "Heracles")
    
    # f. listar las criaturas que no han sido derrotadas
    listar_no_derrotadas(raiz_criaturas)
    
    # h. modifique los nodos de las criaturas Cerbero, Toro de Creta, Cierva Cerinea y Jabalí de Erimanto indicando que Heracles las atrapó (Punto g ya incluido en el nodo)
    capturas_heracles = ["Cerbero", "Toro de Creta", "Cierva de Cerinea", "Jabalí de Erimanto"]
    modificar_captura(raiz_criaturas, capturas_heracles, "Heracles")

    # i. se debe permitir búsquedas por coincidencia (Ejemplo: buscar 'Toro')
    buscar_por_coincidencia(raiz_criaturas, "Toro")
    
    # j. eliminar al Basilisco y a las Sirenas
    raiz_criaturas = eliminar_nodo(raiz_criaturas, "Basilisco")
    raiz_criaturas = eliminar_nodo(raiz_criaturas, "Sirenas")
    print("\n--- j. Eliminación de Nodos ---")
    print("  'Basilisco' y 'Sirenas' eliminados del árbol.")
    print("-" * 50)
    
    # k. modificar el nodo que contiene a las Aves del Estínfalo, agregando que Heracles derroto a varias
    modificar_derrota_criatura(raiz_criaturas, "Aves del Estínfalo", "Heracles")

    # l. modifique el nombre de la criatura Ladón por Dragón Ladón
    raiz_criaturas = modificar_nombre_criatura(raiz_criaturas, "Ladón", "Dragón Ladón")

    # m. realizar un listado por nivel del árbol
    print("\n--- m. Listado por Nivel (BFS) del Árbol Actualizado ---")
    print(f"  Nivel por Nivel: {barrido_por_nivel(raiz_criaturas)}")
    print("-" * 50)
    
    # n. muestre las criaturas capturadas por Heracles
    listar_capturadas_por(raiz_criaturas, "Heracles")

    # Verificación: mostrar info de una criatura capturada
    mostrar_info_criatura(raiz_criaturas, "Cerbero")