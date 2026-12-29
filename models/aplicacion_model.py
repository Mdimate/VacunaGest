import pyodbc

from database.conexion import obtener_conexion
from database.pacientes import obtener_o_crear_paciente
from database.jornadas import obtener_o_crear_jornada


def registrar_atencion(usuario_id, paciente, jornada, vacunas):

    conexion = None

    try:

        if not vacunas:
            raise ValueError(
                "Debe seleccionar al menos un biológico."
            )

        conexion = obtener_conexion()
        conexion.autocommit = False
        cursor = conexion.cursor()

        # 1. Verificar usuario y vacunador autorizado

        cursor.execute("""
            SELECT v.id
            FROM dbo.usuarios_sistema AS u
            INNER JOIN dbo.vacunadores AS v
                ON u.vacunador_id = v.id
            WHERE u.id = ?
            AND u.rol = 'VACUNADOR'
            AND u.activo = 1
            AND u.cambio_clave = 0
            AND v.activo = 1
        """, (usuario_id,))

        vacunador = cursor.fetchone()

        if vacunador is None:
            raise ValueError(
                "El usuario no tiene permisos para registrar vacunas."
            )

        vacunador_id = vacunador[0]

        # 2. Obtener o registrar paciente

        paciente_id = obtener_o_crear_paciente(
            cursor, paciente
        )

        # 3. Obtener o registrar jornada

        jornada_id = obtener_o_crear_jornada(
            cursor, jornada
        )

        # 4. Registrar aplicaciones

        aplicaciones_ids = []
        biologicos_registrados = set()

        for vacuna in vacunas:

            biologico_id = vacuna["biologico_id"]
            tipo_dosis = vacuna["tipo_dosis"].strip()
            fecha_aplicacion = vacuna["fecha_aplicacion"]
            observaciones = vacuna.get("observaciones") or None

            if not tipo_dosis or not fecha_aplicacion:
                raise ValueError(
                    "La dosis y fecha de aplicación son obligatorias."
                )

            if biologico_id in biologicos_registrados:
                raise ValueError(
                    "Hay biológicos repetidos en la atención."
                )

            biologicos_registrados.add(biologico_id)

            # Verificar que el biológico esté activo

            cursor.execute("""
                SELECT id
                FROM dbo.biologicos WITH (HOLDLOCK)
                WHERE id = ?
                AND activo = 1
            """, (biologico_id,))

            if cursor.fetchone() is None:
                raise ValueError(
                    "Uno de los biológicos no está disponible."
                )

            # Guardar aplicación

            cursor.execute("""
                INSERT INTO dbo.aplicaciones (
                    paciente_id,
                    vacunador_id,
                    jornada_id,
                    biologico_id,
                    fecha_aplicacion,
                    tipo_dosis,
                    estado_cargue,
                    observaciones
                )
                OUTPUT INSERTED.id
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                paciente_id,
                vacunador_id,
                jornada_id,
                biologico_id,
                fecha_aplicacion,
                tipo_dosis,
                "PENDIENTE",
                observaciones
            ))

            aplicacion_id = cursor.fetchone()[0]

            aplicaciones_ids.append(aplicacion_id)

        # 5. Confirmar toda la atención

        conexion.commit()

        return {
            "exito": True,
            "mensaje": "Atención registrada correctamente.",
            "paciente_id": paciente_id,
            "jornada_id": jornada_id,
            "vacunador_id": vacunador_id,
            "aplicaciones_ids": aplicaciones_ids,
            "total_aplicaciones": len(aplicaciones_ids)
        }

    except ValueError as error:

        if conexion is not None:
            conexion.rollback()

        return {
            "exito": False,
            "mensaje": str(error)
        }

    except Exception as error:

        if conexion is not None:
            conexion.rollback()

        print("ERROR DE ATENCIÓN:", type(error).__name__)

        return {
            "exito": False,
            "mensaje": (
                "No se pudo confirmar el registro de la atención."
            )
        }

    finally:

        if conexion is not None:
            conexion.close()