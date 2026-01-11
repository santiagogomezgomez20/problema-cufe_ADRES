import sqlite3

# Conectar a la base de datos
conn = sqlite3.connect("facturas_cufe.db")
cursor = conn.cursor()

# Consultar registros
cursor.execute("SELECT * FROM facturas")
registros = cursor.fetchall()

# Mostrar registros con encabezados
print("\n📄 Registros encontrados en la base de datos:\n")
print("{:<3} {:<40} {:<8} {:<70} {:<10}".format("ID", "Archivo", "Páginas", "CUFE (primeros 60 chars)", "Peso (KB)"))
print("-" * 140)
for id, archivo, paginas, cufe, peso in registros:
    print("{:<3} {:<40} {:<8} {:<70} {:<10}".format(id, archivo, paginas, cufe[:60], peso))

conn.close()

