from datetime import date
from database.conexion import obtener_conexion
from database.pacientes import obtener_o_crear_paciente

conexion = None

try:
    conexion = obtener_conexion()
    conexion.autocommit = False
    cursor = conexion.cursor()

    datos = {
        "tipo_documento": "Cédula de ciudadanía",
        "numero_documento": "9999999910",
        "nombre_completo": "Paciente Ficticio Prueba",
        "fecha_nacimiento": date(1998, 5, 15),
        "sexo": "Femenino",
        "genero": "Femenino",
        "nacionalidad": "Colombiana",
        "regimen": "Contributivo",
        "eapb": "EAPB de prueba",
        "tipo_prioridad": "Ninguna",
        "telefono_1": "3000000000",
        "telefono_2": None,
        "direccion": "Dirección ficticia",
        "barrio": "Barrio de prueba",
        "localidad": "Suba"
    }

    paciente_id_1 = obtener_o_crear_paciente(cursor, datos)

    print("Primera consulta:", paciente_id_1)

    paciente_id_2 = obtener_o_crear_paciente(cursor, datos)

    print("Segunda consulta:", paciente_id_2)

    if paciente_id_1 != paciente_id_2:
        raise RuntimeError("Se detectó un paciente duplicado.")

    conexion.rollback()

    print("¡Prueba exitosa!")
    print("No se duplicó el paciente.")
    print("Cambios de prueba revertidos.")

except Exception as error:

    if conexion is not None:
        conexion.rollback()

    print("Error:", type(error).__name__)

finally:

    if conexion is not None:
        conexion.close()