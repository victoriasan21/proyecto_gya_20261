import pandas as pd
import os

# Nombre de tu archivo fuente
ARCHIVO_FUENTE = 'Base V1.xlsx'

def ejecutar_extraccion():
    # Ruta dinámica a la carpeta Data/Raw
    ruta_entrada = os.path.join('Data', 'Raw', ARCHIVO_FUENTE)
    
    print(f"--- Iniciando Extracción de: {ruta_entrada} ---")
    
    # Cargamos el Excel
    datos_crudos = pd.read_excel(ruta_entrada)
    
    print(f"✅ EXTRACCIÓN EXITOSA: {len(datos_crudos)} registros importados.")
    return datos_crudos