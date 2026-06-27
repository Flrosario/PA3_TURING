import graphviz

# 1. Crear un objeto Digraph para el diagrama de la MT bicinta
dot = graphviz.Digraph(comment='MT bicinta - Validador sintactico de formulas', format='png')
dot.attr(rankdir='LR', size='12,12')  # LR = De izquierda a derecha

# 2. Definimos los estados
# NOTA: q0 es un estado normal (un solo círculo). qa y qr son finales (doble círculo).
dot.node('q0', 'q0', shape='circle', style='filled', fillcolor='lightblue')
dot.node('qa', 'qa', shape='doublecircle', style='filled', fillcolor='lightgreen')
dot.node('qr', 'qr', shape='doublecircle', style='filled', fillcolor='lightcoral')

# 3. La matriz de transiciones 
# Formato: (Origen, Destino, Lee_Cinta1, Tope_Cinta2, Mov_Cinta1, Mov_Cinta2, Operación)
transiciones = [
    ('q0', 'q0', '( , { , [', 'cualquiera', 'D', 'guarda / D', 'PUSH'),
    ('q0', 'q0', '| (apertura)', '_ (vacía)', 'D', "guarda '|' / D", 'PUSH'),
    ('q0', 'q0', '| (cierre)', "| (tope '|')", 'D', "borra '|' / I", 'POP'),
    ('q0', 'q0', '0-9, +-*/, a-z', 'cualquiera', 'D', 'S (sin mov)', 'Ignorar'),
    ('q0', 'q0', ')', '( (coincide)', 'D', 'borra / I', 'POP'),
    ('q0', 'q0', '}', '{ (coincide)', 'D', 'borra / I', 'POP'),
    ('q0', 'q0', ']', '[ (coincide)', 'D', 'borra / I', 'POP'),
    ('q0', 'qr', '), }, ]', 'no coincide', 'S', 'S', 'Error: cruce'),
    ('q0', 'qr', '), }, ], |', '_ (vacía)', 'S', 'S', 'Error: sin apert.'),
    ('q0', 'qa', '_ (fin)', '_ (vacía)', 'S', 'S', 'ACEPTA'),
    ('q0', 'qr', '_ (fin)', 'apert. pend.', 'S', 'S', 'Error: sin cerrar')
]

# 4. Algoritmo para agrupar flechas y formatear el texto
aristas_agrupadas = {}
for origen, destino, c1, c2, mov1, mov2, op in transiciones:
    par = (origen, destino)
    if par not in aristas_agrupadas:
        aristas_agrupadas[par] = []
    
    # Creamos una etiqueta formal que se vea bien en el diagrama:
    # [Lee1 ; Lee2] ➞ [Mov1 ; Mov2] (Operación)
    etiqueta = f"[{c1} ; {c2}]  ➞  [{mov1} ; {mov2}]  ({op})"
    aristas_agrupadas[par].append(etiqueta)

# 5. Dibujar las flechas agrupadas
for (origen, destino), condiciones in aristas_agrupadas.items():
    etiqueta_final = "\n".join(condiciones)
    color = 'black'
    if destino == 'qa':
        color = 'darkgreen'
    elif destino == 'qr':
        color = 'firebrick'

    dot.edge(origen, destino, label=etiqueta_final, color=color, fontcolor=color, fontsize='10')

# 6. Renderizar y guardar
print("Generando diagrama")
dot.render('diagrama_mt_bicinta_final', cleanup=True)
print("¡Éxito! Revisa el archivo 'diagrama_mt_bicinta_final.png' en tu carpeta.")