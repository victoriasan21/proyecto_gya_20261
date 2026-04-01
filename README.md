# 📊 Proyecto Final - Pipeline ETL de Ventas

## 🧾 Descripción

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) para el procesamiento de datos de ventas del sector de consumo masivo, comparando el presupuesto vs la venta real durante los últimos dos años.

El pipeline permite limpiar los datos, generar métricas clave de desempeño comercial y producir visualizaciones para análisis exploratorio.

---

## 🎯 Objetivo

Analizar el cumplimiento de ventas frente al presupuesto, identificando el desempeño por regional y clasificando el estado de gestión comercial.

---

## ⚙️ Tecnologías utilizadas

* Python
* pandas
* numpy
* matplotlib
* openpyxl

---

## 📂 Estructura del proyecto

```
Proyecto_Final_GYA/
│
├── Data/
│   ├── Raw/
│   │   └── Base V1.xlsx
│   └── Processed/
│       ├── Base_Final_Limpia.xlsx
│       └── previsualizacion_ventas.png
│
├── SCR/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── pipeline.py
│
├── venv/
├── requirements.txt
└── README.md
```

---

## 🔄 Flujo del pipeline

### 📥 1. Extracción

Se cargan los datos desde un archivo Excel:

```
Data/Raw/Base V1.xlsx
```

---

### 🔄 2. Transformación y limpieza

Se realizan las siguientes operaciones:

* Eliminación de valores nulos en columnas clave
* Imputación de valores faltantes en variables numéricas
* Creación de métricas:

  * **Cumplimiento (%)** = Venta Real / Presupuesto
* Clasificación del estado comercial:

  * 🟢 Meta Alcanzada (≥ 95%)
  * 🟡 En Riesgo (80% - 94%)
  * 🔴 Crítico (< 80%)
* Estandarización de textos (formato título)

---

### 📊 3. Visualización

Se genera un gráfico de barras comparando:

* Venta real vs presupuesto por regional

Archivo generado:

```
Data/Processed/previsualizacion_ventas.png
```

---

### 📤 4. Carga

Se exporta el dataset limpio:

```
Data/Processed/Base_Final_Limpia.xlsx
```

---

## ▶️ Ejecución del proyecto

1. Activar entorno virtual:

```
.\venv\Scripts\Activate.ps1
```

2. Instalar dependencias:

```
pip install -r requirements.txt
```

3. Ejecutar el pipeline:

```
python SCR/pipeline.py
```

---

## 📈 Resultados

* Procesamiento de más de 17,000 registros
* Generación de métricas de cumplimiento comercial
* Clasificación automática del estado de ventas
* Visualización del desempeño por regional
* Exportación de dataset limpio para análisis posterior

---

## 📌 Consideraciones

* Las dependencias están definidas en `requirements.txt`
* El pipeline está diseñado para ser reutilizable con nuevas versiones del archivo fuente

---

## 🚀 Posibles mejoras

* Integración con bases de datos (SQL)
* Automatización del pipeline
* Dashboard interactivo (Power BI o Python)
* Validaciones de calidad de datos más avanzadas
