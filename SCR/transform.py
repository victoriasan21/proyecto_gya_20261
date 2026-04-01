import pandas as pd
import matplotlib.pyplot as plt

def limpiar_y_transformar(df):
    print("--- Iniciando Transformación y Limpieza ---")
    
    # 1. Limpieza básica
    df = df.dropna(subset=['Regional', 'UEN', 'Nombre Cliente'])
    df['Valor Presupuesto'] = df['Valor Presupuesto'].fillna(0)
    df['Valor Venta'] = df['Valor Venta'].fillna(0)
    
    # 2. Columnas adicionales 
    # Convertimos "enero de 2024" a un formato de fecha, pero como no tenemos día, usaremos el primer día del mes
    # Aquí crearemos una columna de 'Estado' basada en el cumplimiento
    df['Cumplimiento_Pct'] = (df['Valor Venta'] / df['Valor Presupuesto']).replace([float('inf')], 0).fillna(0)
    
    # Nueva columna: Semáforo de cumplimiento
    def definir_estado(row):
        if row['Cumplimiento_Pct'] >= 0.95: return 'Meta Alcanzada'
        if row['Cumplimiento_Pct'] >= 0.80: return 'En Riesgo'
        return 'Crítico'
    
    df['Estado_Gestion'] = df.apply(definir_estado, axis=1)
    
    # 3. Homologar textos
    for col in ['Regional', 'Nombre Cliente', 'UEN']:
        df[col] = df[col].astype(str).str.title()
        
    print(f"✅ TRANSFORMACIÓN COMPLETADA: {len(df)} registros.")
    return df

def generar_visualizacion_previa(df):
    print("--- Generando Previsualización de Datos ---")
    # Agrupamos por Regional para ver el cumplimiento general
    resumen = df.groupby('Regional')[['Valor Venta', 'Valor Presupuesto']].sum()
    
    resumen.plot(kind='bar', figsize=(10, 6))
    plt.title('Venta Real vs Presupuesto por Regional')
    plt.ylabel('Valores en Pesos')
    plt.xlabel('Regional')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Guardamos la imagen
    plt.savefig('Data/Processed/previsualizacion_ventas.png')
    print("✅ Insight generado: Gráfico guardado en Data/Processed/")
