
from psycopg2 import IntegrityError
from database.conexion import obtener_conexion


def registrar_paciente(datos):
    conexion = None

    try:
        conexion = obtener_conexion()

        with conexion.cursor() as cursor:
            consulta = """
                INSERT INTO pacientes (
                    tipo_documento,
                    numero_documento,
                    nombre_completo,
                    fecha_nacimiento,
                    sexo,
                    genero,
                    nacionalidad,
                    regimen,
                    eapb,
                    tipo_prioridad,
                    telefono_1,
                    telefono_2,
                    direccion,
                    barrio,
                    localidad
                )
                VALUES (
                    %(tipo_documento)s,
                    %(numero_documento)s,
                    %(nombre_completo)s,
                    %(fecha_nacimiento)s,
                    %(sexo)s,
                    %(genero)s,
                    %(nacionalidad)s,
                    %(regimen)s,
                    %(eapb)s,
                    %(tipo_prioridad)s,
                    %(telefono_1)s,
                    %(telefono_2)s,
                    %(direccion)s,
                    %(barrio)s,
                    %(localidad)s
                )
                RETURNING id;
            """

            cursor.execute(consulta, datos)
            paciente_id = cursor.fetchone()[0]

        conexion.commit()

        return {
            "exito": True,
            "mensaje": "Paciente registrado correctamente.",
            "paciente_id": paciente_id
        }

    except IntegrityError as error: 
        if conexion: 
            conexion.rollback()

            print("ERROR DE INTEGRIDAD: ")
            print(error)

        return { 
            "exito": False,
            "mensaje":"PostgreSQL rechazo el registro. Revisa la terminal"
        }

    except Exception as error:
        if conexion:
            conexion.rollback()

        return {
            "exito": False,
            "mensaje": f"No se pudo registrar el paciente: {error}"
        }

    finally:
        if conexion:
            conexion.close()
