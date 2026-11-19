
from database.conexion import obtener_conexion

try:
    conexion = obtener_conexion()

    print("¡Conexión exitosa con PostgreSQL!")

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
        AND table_type = 'BASE TABLE'
        ORDER BY table_name;
    """)

    tablas = cursor.fetchall()

    print("\nTABLAS EN VACUNAGEST:")
    for tabla in tablas:
        print(f" - {tabla[0]}")

    print(f"\nTotal de tablas: {len(tablas)}")

except Exception as error:
    print(f"Error de conexión: {error}")

finally:
    if "cursor" in locals():
        cursor.close()

    if "conexion" in locals():
        conexion.close()
