from database.conexion import obtener_conexion


def listar_biologicos():
    conexion = None

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT
                id,
                nombre_biologico
            FROM dbo.biologicos
            WHERE activo = 1
            ORDER BY nombre_biologico
        """)

        biologicos = [
            {
                "id": fila[0],
                "nombre_biologico": fila[1]
            }
            for fila in cursor.fetchall()
        ]

        return {
            "exito": True,
            "biologicos": biologicos
        }

    except Exception as e:
        print("Error al consultar:", type(e).__name__)

        return {
            "exito": False,
            "mensaje": "No fue posible consultar los biológicos.",
            "biologicos": []
        }

    finally:
        if conexion is not None:
            conexion.close()