"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""

# pylint: disable=import-outside-toplevel

import pandas as pd
import re 

def pregunta_01():
    """
    Construya y retorne un dataframe de Pandas a partir del archivo
    'files/input/clusters_report.txt'. Los requierimientos son los siguientes:

    - El dataframe tiene la misma estructura que el archivo original.
    - Los nombres de las columnas deben ser en minusculas, reemplazando los
      espacios por guiones bajos.
    - Las palabras clave deben estar separadas por coma y con un solo
      espacio entre palabra y palabra.


    """
    with open("files/input/clusters_report.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    # Encontrar donde empiezan los datos (después de la línea de guiones)
    data_start = 0
    for i, line in enumerate(lines):
        if "---" in line:
            data_start = i + 1
            break
    
    # Extraer datos
    clusters = []
    cantidades = []
    porcentajes = []
    palabras_clave = []
    
    current_cluster = None
    current_text = []
    
    for line in lines[data_start:]:
        line = line.rstrip()
        
        if not line:  # Línea vacía
            continue
        
        # Verificar si la línea comienza con un número (nuevo cluster)
        match = re.match(r'^\s+(\d+)\s+(\d+)\s+([\d,]+)\s+%\s+(.+)$', line)
        
        if match:
            # Si ya teníamos un cluster anterior, guardarlo
            if current_cluster is not None:
                palabras_clave.append(' '.join(current_text))
            
            # Nuevo cluster
            current_cluster = int(match.group(1))
            cantidad = int(match.group(2))
            porcentaje = float(match.group(3).replace(',', '.'))
            texto = match.group(4).strip()
            
            clusters.append(current_cluster)
            cantidades.append(cantidad)
            porcentajes.append(porcentaje)
            current_text = [texto]
        else:
            # Es una continuación del texto de palabras clave
            if current_cluster is not None:
                current_text.append(line.strip())
    
    # No olvidar el último cluster
    if current_cluster is not None:
        palabras_clave.append(' '.join(current_text))
    
    # Limpiar las palabras clave
    palabras_clave_cleaned = []
    for texto in palabras_clave:
        # Eliminar espacios múltiples
        texto = re.sub(r'\s+', ' ', texto)
        # Eliminar el punto final si existe
        texto = texto.rstrip('.')
        palabras_clave_cleaned.append(texto)
    
    # Crear DataFrame
    df = pd.DataFrame({
        'cluster': clusters,
        'cantidad_de_palabras_clave': cantidades,
        'porcentaje_de_palabras_clave': porcentajes,
        'principales_palabras_clave': palabras_clave_cleaned
    })
    
    return df