import sys
import os
import time


sys.path.append(os.path.dirname(__file__))

import extract
import transform
import load

def ejecutar_pipeline():
    inicio_tiempo = time.time()
    print("INICIANDO PIPELINE ETL")
    
    # 1. EXTRACCIÓN
    df_crudo = extract.ejecutar_extraccion()
    
    # 2. TRANSFORMACIÓN + INSIGHTS
    df_limpio = transform.limpiar_y_transformar(df_crudo)
    transform.generar_visualizacion_previa(df_limpio)
    
    # 3. CARGA
    load.cargar_datos(df_limpio, 'Base_Final_Limpia.xlsx')
    
    fin_tiempo = time.time()
    print(f"\n---  MÉTRICAS DE CONSUMO ETL ---")
    print(f"Tiempo total: {fin_tiempo - inicio_tiempo:.2f} seg")
    print(f"---  PIPELINE FINALIZADO CON ÉXITO  ---")

if __name__ == "__main__":
    ejecutar_pipeline()