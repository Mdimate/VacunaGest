
from database.conexion import obtener_conexion

try:
    conexion = obtener_conexion()
    print("¡Conexión exitosa con SQL Server!")

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT TABLE_NAME
        FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_TYPE = 'BASE TABLE'
        ORDER BY TABLE_NAME
    """)

    print("\n===== TABLAS EN VACUNAGEST =====")

    for tabla in cursor.fetchall():
        print(tabla[0])

    cursor.close()
    conexion.close()

except Exception as error:
    print("Error de conexión:", error)
