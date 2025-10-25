# ==============================================================================
# CONSIGNAS 1 y 2: LISTAS DE SUPERHÉROES y JEDIS
# ==============================================================================

# --- ESTRUCTURA DE DATOS: SUPERHÉROES ---
superheroes = [
    {
        "nombre": "Spider-Man",
        "año_aparicion": 1962,
        "casa": "Marvel",
        "biografia": "Peter Parker, mordido por una araña radiactiva, lucha contra el crimen en Nueva York."
    },
    {
        "nombre": "Superman",
        "año_aparicion": 1938,
        "casa": "DC",
        "biografia": "Kryptoniano enviado a la Tierra, Kal-El usa sus poderes para proteger a la humanidad."
    },
    {
        "nombre": "Wonder Woman",
        "año_aparicion": 1941,
        "casa": "DC",
        "biografia": "Princesa amazona Diana de Themyscira, defensora de la verdad y la vida."
    },
    {
        "nombre": "Iron Man",
        "año_aparicion": 1963,
        "casa": "Marvel",
        "biografia": "Tony Stark, genio, multimillonario, playboy, filántropo, que usa una armadura de alta tecnología."
    },
    {
        "nombre": "Batman",
        "año_aparicion": 1939,
        "casa": "DC",
        "biografia": "Bruce Wayne, utiliza inteligencia y tecnología para combatir el crimen."
    }
]

# --- FUNCIONES BÁSICAS DE SUPERHÉROES ---
def agregar_superheroe(lista, nombre, año, casa, biografia):
    """Agrega un nuevo superhéroe a la lista."""
    lista.append({"nombre": nombre, "año_aparicion": año, "casa": casa, "biografia": biografia})
    print(f"'{nombre}' agregado a la lista.")

def mostrar_todos_los_superheroes(lista):
    """Muestra la información básica de todos los superhéroes."""
    print("\n--- Lista Completa de Superhéroes ---")
    for heroe in lista:
        print(f"  Nombre: {heroe['nombre']} | Casa: {heroe['casa']} | Año: {heroe['año_aparicion']}")
    print("-" * 40)

def buscar_superheroe_por_nombre(lista, nombre):
    """Busca y devuelve el diccionario del superhéroe por nombre."""
    nombre_busqueda = nombre.strip().lower()
    for heroe in lista:
        if heroe['nombre'].lower() == nombre_busqueda:
            return heroe
    return None

# --- ESTRUCTURA DE DATOS: JEDIS ---
jedis = [
    {"nombre": "Yoda", "maestros": [], "sables_luz": ["verde"], "especie": "Yoda's Species"},
    {"nombre": "Luke Skywalker", "maestros": ["Obi-Wan Kenobi", "Yoda"], "sables_luz": ["azul", "verde"], "especie": "humana"},
    {"nombre": "Ahsoka Tano", "maestros": ["Anakin Skywalker"], "sables_luz": ["verde", "amarillo", "blanco"], "especie": "togruta"},
    {"nombre": "Mace Windu", "maestros": ["Yoda", "Cossam Mas"], "sables_luz": ["violeta"], "especie": "humana"},
    {"nombre": "Kit Fisto", "maestros": ["Yoda"], "sables_luz": ["verde"], "especie": "nautolano"},
    {"nombre": "Plo Koon", "maestros": ["Yoda", "Tyvokka"], "sables_luz": ["naranja"], "especie": "kel dor"},
    {"nombre": "Aayla Secura", "maestros": ["Quinlan Vos"], "sables_luz": ["azul", "verde"], "especie": "twi'lek"},
    {"nombre": "Ki-Adi-Mundi", "maestros": ["Yoda", "Sharad Hett"], "sables_luz": ["azul"], "especie": "cereano"},
    {"nombre": "Qui-Gon Jinn", "maestros": ["Conde Dooku"], "sables_luz": ["verde"], "especie": "humana"},
]

# --- FUNCIONES PARA LA LISTA DE JEDIS ---
def listar_jedis_ordenados(lista_jedis):
    """a. Ordena y lista los Jedis por nombre y luego por especie."""
    print("\n--- a. Listado Ordenado por Nombre ---")
    for j in sorted(lista_jedis, key=lambda j: j['nombre']):
        print(f"- {j['nombre']} (Especie: {j['especie']})")
    print("\n--- a. Listado Ordenado por Especie ---")
    for j in sorted(lista_jedis, key=lambda j: j['especie']):
        print(f"- {j['especie']} (Nombre: {j['nombre']})")

def mostrar_informacion_por_nombres(lista_jedis, nombres):
    """b. Muestra la información completa de Jedis específicos."""
    print(f"\n--- b. Información Detallada de {', '.join(nombres)} ---")
    for nombre_buscado in nombres:
        jedi = next((j for j in lista_jedis if j['nombre'] == nombre_buscado), None)
        if jedi:
            print(f"\nJedi: {jedi['nombre']}")
            print(f"  Maestros: {', '.join(jedi['maestros']) if jedi['maestros'] else 'Ninguno conocido'}")
            print(f"  Sables de Luz: {', '.join(jedi['sables_luz'])}")
            print(f"  Especie: {jedi['especie']}")
        else:
            print(f"\n¡Advertencia! No se encontró a {nombre_buscado}.")

def mostrar_padawans_de_maestros(lista_jedis, maestros_buscados, actividad_letra):
    """c. y h. Muestra los aprendices (padawans) de los maestros especificados."""
    print(f"\n--- {actividad_letra}. Padawans (Aprendices) de Maestros ---")
    for maestro in maestros_buscados:
        aprendices = [jedi['nombre'] for jedi in lista_jedis if maestro in jedi['maestros']]
        if aprendices:
            print(f"- **{maestro}** entrenó a: {', '.join(aprendices)}")
        else:
            print(f"- **{maestro}**: No se encontraron padawans en esta lista.")

def mostrar_jedis_por_especie(lista_jedis, especies_buscadas):
    """d. Lista los Jedis que pertenecen a las especies especificadas."""
    especies_bajas = [e.lower() for e in especies_buscadas]
    jedis_encontrados = [
        jedi['nombre'] for jedi in lista_jedis 
        if jedi['especie'].lower() in especies_bajas
    ]
    print(f"\n--- d. Jedis de especie {', '.join(especies_buscadas).title()} ---")
    print(f"Jedis: {', '.join(jedis_encontrados)}")

def listar_jedis_que_comienzan_con(lista_jedis, letra):
    """e. Lista los Jedis cuyo nombre comienza con la letra especificada."""
    letra_mayus = letra.strip()[0].upper()
    jedis_filtrados = [jedi['nombre'] for jedi in lista_jedis if jedi['nombre'].startswith(letra_mayus)]
    print(f"\n--- e. Jedis que comienzan con '{letra_mayus}' ---")
    print(f"Jedis: {', '.join(jedis_filtrados)}")

def mostrar_jedis_multi_sable(lista_jedis):
    """f. Muestra los Jedis que han usado sables de luz de más de un color."""
    jedis_multi = [jedi['nombre'] for jedi in lista_jedis if len(jedi['sables_luz']) > 1]
    print("\n--- f. Jedis que usaron sable de más de un color ---")
    print(f"Jedis: {', '.join(jedis_multi)}")

def mostrar_jedis_por_color_sable(lista_jedis, colores_buscados):
    """g. Muestra los Jedis que usaron alguno de los colores de sable de luz especificados."""
    colores_bajos = [c.lower() for c in colores_buscados]
    jedis_por_color = set()
    for jedi in lista_jedis:
        if any(sable.lower() in colores_bajos for sable in jedi['sables_luz']):
            jedis_por_color.add(jedi['nombre'])
    print(f"\n--- g. Jedis que usaron sable {', '.join(colores_buscados)} ---")
    print(f"Jedis: {', '.join(sorted(list(jedis_por_color)))}")


# ==============================================================================
# CONSIGNAS 3: ÁRBOL DE SUPERHÉROES Y VILLANOS DEL MCU
# ==============================================================================

# --- ESTRUCTURA DEL NODO Y DEL ÁRBOL ---
class NodoArbol:
    """Representa un nodo en el Árbol Binario de Búsqueda."""
    def __init__(self, nombre, es_heroe):
        self.nombre = nombre
        self.es_heroe = es_heroe  # True para héroe, False para villano
        self.izquierdo = None
        self.derecho = None

def insertar_nodo(raiz, nombre, es_heroe):
    """Inserta un nuevo nodo en el ABB, ordenado por nombre."""
    if raiz is None:
        return NodoArbol(nombre, es_heroe)
    if nombre < raiz.nombre:
        raiz.izquierdo = insertar_nodo(raiz.izquierdo, nombre, es_heroe)
    elif nombre > raiz.nombre:
        raiz.derecho = insertar_nodo(raiz.derecho, nombre, es_heroe)
    return raiz

def inorden(raiz, funcion_procesado):
    """Realiza un barrido inorden y aplica una función a cada nodo."""
    if raiz is not None:
        inorden(raiz.izquierdo, funcion_procesado)
        funcion_procesado(raiz)
        inorden(raiz.derecho, funcion_procesado)

def recolectar_personajes(raiz, es_heroe_buscado=None):
    """Recolecta y retorna una lista de personajes que cumplen la condición de héroe/villano."""
    lista = []
    def procesar(nodo):
        if es_heroe_buscado is None or nodo.es_heroe == es_heroe_buscado:
            lista.append(nodo.nombre)
    inorden(raiz, procesar)
    return lista

# Inicialización del Árbol de la MCU
raiz_mcu = None
personajes_mcu = [
    ("Iron Man", True), ("Thanos", False), ("Capitán América", True), 
    ("Loki", False), ("Thor", True), ("Hulk", True), ("Red Skull", False), 
    ("Doctor Stange", True), ("Black Widow", True), ("Ultron", False), 
    ("Nebula", True), ("Venom", False)
]
for nombre, es_heroe in personajes_mcu:
    raiz_mcu = insertar_nodo(raiz_mcu, nombre, es_heroe)

# --- FUNCIONES PARA EL ÁRBOL DEL MCU ---

def listar_villanos_ordenados(raiz):
    """b. Lista los villanos ordenados alfabéticamente (por inorden)."""
    villanos = recolectar_personajes(raiz, es_heroe_buscado=False)
    print("\n--- b. Villanos Ordenados Alfabéticamente ---")
    print(f"Villanos: {', '.join(villanos)}")

def listar_heroes_con_c(raiz):
    """c. Muestra los superhéroes cuyo nombre empieza con 'C'."""
    heroes_c = []
    def procesar(nodo):
        if nodo.es_heroe and nodo.nombre.startswith('C'):
            heroes_c.append(nodo.nombre)
    inorden(raiz, procesar)
    print("\n--- c. Superhéroes que empiezan con 'C' ---")
    print(f"Héroes con 'C': {', '.join(heroes_c)}")

def contar_superheroes(raiz):
    """d. Cuenta el número de superhéroes (es_heroe = True)."""
    contador = 0
    def procesar(nodo):
        nonlocal contador
        if nodo.es_heroe:
            contador += 1
    inorden(raiz, procesar)
    return contador

def buscar_por_proximidad_y_modificar(raiz, nombre_erroneo, nombre_correcto):
    """e. Busca un nodo por proximidad (contiene el texto) y modifica su nombre."""
    encontrado = None
    
    # Búsqueda simple (inorden o iterativa, aquí usamos la iterativa para simplicidad)
    pila = [raiz]
    while pila:
        actual = pila.pop()
        if nombre_erroneo in actual.nombre:
            encontrado = actual
            break
        if actual.derecho: pila.append(actual.derecho)
        if actual.izquierdo: pila.append(actual.izquierdo)
            
    if encontrado:
        print(f"\n--- e. Modificación de Nombre por Proximidad ---")
        print(f"Nombre encontrado (mal cargado): {encontrado.nombre}")
        encontrado.nombre = nombre_correcto
        print(f"Nombre corregido a: {encontrado.nombre}")
        return True
    return False

def listar_heroes_descendente(raiz):
    """f. Lista los superhéroes en orden alfabético descendente."""
    heroes_descendente = []
    def inorden_inverso_procesar(raiz):
        if raiz is not None:
            inorden_inverso_procesar(raiz.derecho)
            if raiz.es_heroe:
                heroes_descendente.append(raiz.nombre)
            inorden_inverso_procesar(raiz.izquierdo)
    inorden_inverso_procesar(raiz)
    print("\n--- f. Superhéroes Ordenados Descendentemente ---")
    print(f"Héroes: {', '.join(heroes_descendente)}")

def generar_bosque(raiz_original):
    """g. Genera dos nuevos árboles: uno de héroes y uno de villanos."""
    raiz_heroes = None
    raiz_villanos = None
    
    def procesar(nodo):
        nonlocal raiz_heroes, raiz_villanos
        if nodo.es_heroe:
            raiz_heroes = insertar_nodo(raiz_heroes, nodo.nombre, nodo.es_heroe)
        else:
            raiz_villanos = insertar_nodo(raiz_villanos, nodo.nombre, nodo.es_heroe)
    inorden(raiz_original, procesar)
    return raiz_heroes, raiz_villanos

def contar_nodos_arbol(raiz):
    """g.I. Cuenta todos los nodos de un árbol (sin filtrar)."""
    if raiz is None: return 0
    return 1 + contar_nodos_arbol(raiz.izquierdo) + contar_nodos_arbol(raiz.derecho)

def barrido_ordenado_arbol(raiz, tipo):
    """g.II. Realiza un barrido inorden (ordenado) en el árbol dado."""
    personajes = recolectar_personajes(raiz, es_heroe_buscado=None)
    print(f"\n--- g.II. Barrido Ordenado: Árbol de {tipo} ---")
    print(f"Nombres ({tipo}): {', '.join(personajes)}")

# ==============================================================================
# EJECUCIÓN PRINCIPAL DEL CÓDIGO
# ==============================================================================

if __name__ == '__main__':
    
    # -------------------------------------------------------------------------
    # PARTE 1: SUPERHÉROES (CONSIGNA ORIGINAL SIN ACTIVIDADES ESPECIFICADAS)
    # -------------------------------------------------------------------------
    print("==============================================")
    print("  PARTE 1: SUPERHÉROES (Funciones Básicas) ")
    print("==============================================")
    
    # Ejemplo de uso de las funciones básicas de Superhéroes
    mostrar_todos_los_superheroes(superheroes)
    agregar_superheroe(superheroes, "Capitán América", 1941, "Marvel", "Soldado mejorado.")
    heroe_b = buscar_superheroe_por_nombre(superheroes, "Batman")
    print(f"Búsqueda de Batman: {'Encontrado' if heroe_b else 'No Encontrado'}")

    # -------------------------------------------------------------------------
    # PARTE 2: JEDIS (ACTIVIDADES a-h)
    # -------------------------------------------------------------------------
    print("\n\n==============================================")
    print("        PARTE 2: JEDIS (Actividades a-h)      ")
    print("==============================================")
    
    listar_jedis_ordenados(jedis) # a.
    mostrar_informacion_por_nombres(jedis, ["Ahsoka Tano", "Kit Fisto"]) # b.
    mostrar_padawans_de_maestros(jedis, ["Yoda", "Luke Skywalker"], "c") # c.
    mostrar_jedis_por_especie(jedis, ["humana", "twi'lek"]) # d.
    listar_jedis_que_comienzan_con(jedis, "A") # e.
    mostrar_jedis_multi_sable(jedis) # f.
    mostrar_jedis_por_color_sable(jedis, ["amarillo", "violeta"]) # g.
    mostrar_padawans_de_maestros(jedis, ["Qui-Gon Jinn", "Mace Windu"], "h") # h.

    # -------------------------------------------------------------------------
    # PARTE 3: ÁRBOL DEL MCU (ACTIVIDADES b-g)
    # -------------------------------------------------------------------------
    print("\n\n==============================================")
    print("     PARTE 3: ÁRBOL DEL MCU (Actividades)     ")
    print("==============================================")
    
    listar_villanos_ordenados(raiz_mcu) # b.
    listar_heroes_con_c(raiz_mcu) # c.
    print(f"\n--- d. Total de Superhéroes ---") # d.
    print(f"Cantidad de superhéroes: {contar_superheroes(raiz_mcu)}")
    buscar_por_proximidad_y_modificar(raiz_mcu, "Doctor Stange", "Doctor Strange") # e.
    listar_heroes_descendente(raiz_mcu) # f.
    
    # g. Generar Bosque y Tareas I y II
    print("\n--- g. Generación del Bosque (Héroes y Villanos) ---")
    raiz_heroes, raiz_villanos = generar_bosque(raiz_mcu)
    print("Bosque generado (dos nuevos árboles ABB).")
    
    print(f"\n--- g.I. Conteo de Nodos por Árbol ---")
    print(f"Nodos en el Árbol de Héroes: {contar_nodos_arbol(raiz_heroes)}")
    print(f"Nodos en el Árbol de Villanos: {contar_nodos_arbol(raiz_villanos)}")
    
    barrido_ordenado_arbol(raiz_heroes, "Héroes") # g.II.
    barrido_ordenado_arbol(raiz_villanos, "Villanos") # g.II.