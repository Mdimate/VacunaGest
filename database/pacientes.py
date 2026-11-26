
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
