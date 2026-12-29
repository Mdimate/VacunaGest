from datetime import date
from database.conexion import obtener_conexion
from database.jornadas import obtener_o_crear_jornada

conexion = None

try:
    conexion = obtener_conexion()
    conexion.autocommit = False
    cursor = conexion.cursor()

    datos = {
        "nombre_jornada": "Jornada de prueba",
        "localidad_jornada": "Suba",
        "fecha_jornada": date.today(),
        "codigo_predio": "PRUEBA001"
    }

    jornada_id_1 = obtener_o_crear_jornada(cursor, datos)

    print("Primera consulta:", jornada_id_1)

    jornada_id_2 = obtener_o_crear_jornada(cursor, datos)

    print("Segunda consulta:", jornada_id_2)

    if jornada_id_1 != jornada_id_2:
        raise RuntimeError("Se detectó una jornada duplicada.")

    conexion.commit()

    print("¡Prueba exitosa!")
    print("No se duplicó la jornada.")

except Exception as e:
    if conexion is not None:
        conexion.rollback()

    print("Error:", e)

finally:
    if conexion is not None:
        conexion.close()