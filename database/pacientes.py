
import pyodbc
from database.conexion import obtener_conexion


def registrar_paciente(datos):
    conexion = None
    cursor = None

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        consulta = """
            INSERT INTO dbo.pacientes (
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
            OUTPUT INSERTED.id
            VALUES (
                ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?
            );
        """

        valores = (
            datos["tipo_documento"],
            datos["numero_documento"],
            datos["nombre_completo"],
            datos["fecha_nacimiento"],
            datos["sexo"],
            datos["genero"],
            datos["nacionalidad"],
            datos["regimen"],
            datos["eapb"],
            datos["tipo_prioridad"],
            datos["telefono_1"],
            datos["telefono_2"] or None,
            datos["direccion"],
            datos["barrio"],
            datos["localidad"]
        )

        cursor.execute(consulta, valores)

        paciente_id = cursor.fetchone()[0]

        conexion.commit()

        return {
            "exito": True,
            "mensaje": "Paciente registrado correctamente.",
            "paciente_id": paciente_id
        }

    except pyodbc.IntegrityError as error:

        if conexion is not None:
            conexion.rollback()

        print("ERROR DE INTEGRIDAD:", error)

        return {
            "exito": False,
            "mensaje": "SQL Server rechazó el registro. Verifica los datos."
        }

    except Exception as error:

        if conexion is not None:
            conexion.rollback()

        print("ERROR DE REGISTRO:", error)

        return {
            "exito": False,
            "mensaje": "No se pudo registrar el paciente."
        }

    finally:

        if cursor is not None:
            cursor.close()

        if conexion is not None:
            conexion.close()
def obtener_o_crear_paciente(cursor, datos):

    tipo_documento = datos["tipo_documento"].strip()
    numero_documento = datos["numero_documento"].strip()

    if not tipo_documento or not numero_documento:
        raise ValueError(
            "El tipo y número de documento son obligatorios."
        )

    # Buscar si el paciente ya existe
    cursor.execute("""
        SELECT id
        FROM dbo.pacientes WITH (UPDLOCK, HOLDLOCK)
        WHERE tipo_documento = ?
        AND numero_documento = ?
    """, (
        tipo_documento,
        numero_documento
    ))

    paciente = cursor.fetchone()

    if paciente:
        return paciente[0]

    # Registrar al paciente si no existe
    cursor.execute("""
        INSERT INTO dbo.pacientes (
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
        OUTPUT INSERTED.id
        VALUES (
            ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?
        )
    """, (
        tipo_documento,
        numero_documento,
        datos["nombre_completo"],
        datos["fecha_nacimiento"],
        datos["sexo"],
        datos["genero"],
        datos["nacionalidad"],
        datos["regimen"],
        datos["eapb"],
        datos["tipo_prioridad"],
        datos["telefono_1"],
        datos["telefono_2"] or None,
        datos["direccion"],
        datos["barrio"],
        datos["localidad"]
    ))

    return cursor.fetchone()[0]