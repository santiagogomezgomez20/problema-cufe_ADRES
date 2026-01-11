import os
import re
import sqlite3
from PyPDF2 import PdfReader

# ==============================
# CONFIGURACIÓN
# ==============================

# Carpeta donde están los PDFs (subcarpeta al lado del script)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CARPETA_PDFS = os.path.join(BASE_DIR, "Archivos CUFE")

# Base de datos
NOMBRE_DB = "facturas_cufe.db"

# Expresión regular del CUFE (la pedida en el enunciado)
EXPRESION_CUFE = r"([0-9a-fA-F]{95,100})"

# ==============================
# BASE DE DATOS
# ==============================

conn = sqlite3.connect(NOMBRE_DB)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS facturas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    archivo TEXT,
    paginas INTEGER,
    cufe TEXT,
    peso_kb REAL
)
""")
conn.commit()

# ==============================
# PROCESAMIENTO DE PDFs
# ==============================

print("📂 Buscando PDFs en:", CARPETA_PDFS)

if not os.path.exists(CARPETA_PDFS):
    print("❌ ERROR: La carpeta 'Archivos CUFE' no existe.")
    exit(1)

total = 0

for archivo in os.listdir(CARPETA_PDFS):
    if archivo.lower().endswith(".pdf"):
        total += 1
        ruta = os.path.join(CARPETA_PDFS, archivo)

        try:
            print(f"\n📄 Procesando: {archivo}")

            reader = PdfReader(ruta)
            num_paginas = len(reader.pages)

            texto = ""
            for pagina in reader.pages:
                texto += pagina.extract_text() or ""

            # Limpiar saltos de línea
            texto_limpio = texto.replace("\n", "").replace(" ", "")

            # Buscar CUFE
            coincidencia = re.search(EXPRESION_CUFE, texto_limpio)
            if coincidencia:
                cufe = coincidencia.group(1)
                print("   ✅ CUFE encontrado (primeros 20 chars):", cufe[:20], "...")
            else:
                cufe = "No encontrado"
                print("   ⚠️ CUFE NO encontrado")

            # Tamaño en KB
            peso_kb = round(os.path.getsize(ruta) / 1024, 2)

            # Insertar en DB
            cursor.execute("""
                INSERT INTO facturas (archivo, paginas, cufe, peso_kb)
                VALUES (?, ?, ?, ?)
            """, (archivo, num_paginas, cufe, peso_kb))

            print("   💾 Guardado en base de datos")

        except Exception as e:
            print(f"   ❌ Error procesando {archivo}: {e}")

# ==============================
# FINALIZAR
# ==============================

conn.commit()
conn.close()

print("\n==============================")
print(f"🎉 Proceso finalizado. PDFs procesados: {total}")
print("📦 Datos guardados en: facturas_cufe.db")
print("==============================")

