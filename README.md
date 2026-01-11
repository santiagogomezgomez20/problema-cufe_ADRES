# 📝 Prueba técnica para Desarrollador Junior - ADRES
Este proyecto en Python resuelve el segundo problema de la prueba técnica para ADRES. El objetivo es extraer el CUFE (Código Único de Factura Electrónica) de un conjunto de facturas en formato PDF y almacenar la información relevante en una base de datos SQLite.

## Estructura del proyecto

Problema CUFE/
│
├── Archivos CUFE/ # Carpeta con los 10 archivos PDF
├── extraer_cufe.py # Script principal de extracción
├── ver_facturas.py # Script para visualizar la base de datos
├── facturas_cufe.db # Base de datos SQLite generada automáticamente
└── README.md # Este archivo


## Requisitos

- Python 3.10+
- Paquetes: `PyPDF2`, `sqlite3` (incluido en la librería estándar)


## Lógica del script extraer_cufe.py

El script realiza las siguientes tareas:

1. Recorre todos los archivos .pdf en la carpeta Archivos CUFE
2. Extrae el texto completo de cada factura
3. Busca el CUFE usando la siguiente expresión regular: (\b([0-9a-fA-F]\n*){95,100}\b)
4. Obtiene el número de páginas del PDF y su peso (en KB)
5. Guarda los datos en una base de datos facturas_cufe.db


## Datos almacenados por cada factura:

- Nombre del archivo
- Número de páginas
- CUFE extraído
- Tamaño del archivo en KB


## Visualización de resultados

Los resultandos se observan al ejecutar el script ver_facturas.py para ver en consola los registros almacenados. Solo abrir la terminal y poner: python ver_facturas.py


## Autor

Santiago Gómez Gómez
Fecha: Enero de 2026 
Vacante: Desarrollador Junior - ADRES