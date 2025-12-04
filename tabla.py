import sqlite3

conn = sqlite3.connect('inventariofinal.db')


conn.execute(
'''
CREATE TABLE IF NOT EXISTS productos
(ID INTEGER PRIMARY KEY AUTOINCREMENT,
nombre      TEXT            NOT NULL,
precio       REAL             NOT NULL,
cantidad     INT             NOT NULL,
descripcion TEXT            NOT NULL,
categoria    TEXT            NOT NULL,
fecha       TEXT            NOT NULL)
''')

cursor = conn.cursor()


cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print("Tablas:", cursor.fetchall())

# Mostrar columnas
cursor.execute("PRAGMA table_info(productos)")
print("Columnas:", cursor.fetchall())

# Mostrar contenido
cursor.execute("SELECT * FROM productos")
print("Contenido:", cursor.fetchall())

conn.close()