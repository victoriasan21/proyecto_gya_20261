import os
import pandas as pd

def cargar_datos(df, nombre_salida):
    print("--- Iniciando Carga de Datos ---")
    
    # Definimos la ruta de la carpeta de salida (Data/Processed)
    ruta_salida = os.path.join('Data', 'Processed', nombre_salida)
    
    # Guardamos el DataFrame limpio en un nuevo archivo Excel
    df.to_excel(ruta_salida, index=False)
    
    print(f"✅ CARGA EXITOSA: Archivo guardado en {ruta_salida}")