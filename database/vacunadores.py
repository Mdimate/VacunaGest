
import re
import logging
import pyodbc

from argon2 import PasswordHasher
from database.conexion import obtener_conexion

ph = PasswordHasher()
logger = logging.getLogger(__name__)


def crear_vacunador(solicitante_id, datos):

    conexion = None
    cursor = None

    nombre = datos["nombre_completo"].strip()
    documento = datos["numero_documento"].strip()
    correo = datos["correo"].strip().lower()
    clave = datos["clave"]

    # 1. Validar los datos

    if not 3 <= len(nombre) <= 150:
        return {
            "exito": False,
            "mensaje": "El nombre debe tener entre 3 y 150 caracteres."
        }

    if not re.fullmatch(r"[0-9]{3,40}", documento):
        return {
            "exito": False,
            "mensaje": "El número de documento no es válido."
        }

    if len(correo) > 150 or not re.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+", correo
    ):
        return {
            "exito": False,
            "mensaje": "El correo electrónico no es válido."
        }

    if len(clave) < 12 or clave == documento:
        return {
            "exito": False,
            "mensaje": "La contraseña debe tener mínimo 12 caracteres y ser diferente al documento."
        }

    try:

        conexion = obtener_conexion()
        conexion.autocommit = False
        cursor = conexion.cursor()

        # 2. Verificar permisos del administrador

        cursor.execute("""
            SELECT id
            FROM dbo.usuarios_sistema
            WHERE id = ?
                AND rol = 'ADMINISTRADOR'
                AND activo = 1
                AND cambio_clave = 0
        """, (solicitante_id,))

        if cursor.fetchone() is None:
            return {
                "exito": False,
                "mensaje": "No tiene permisos para crear vacunadores."
            }

        # 3. Generar el hash de la contraseña

        clave_hash = ph.hash(clave)

        # 4. Crear el perfil del vacunador

        cursor.execute("""
            INSERT INTO dbo.vacunadores (
                nombre_completo,
                numero_documento,
                correo,
                activo,
                fecha_registro
            )
            OUTPUT INSERTED.id
            VALUES (?, ?, ?, 1, SYSDATETIMEOFFSET())
        """, (nombre, documento, correo))

        vacunador_id = cursor.fetchone()[0]

        # 5. Crear la cuenta de acceso

        cursor.execute("""
            INSERT INTO dbo.usuarios_sistema (
                vacunador_id,
                nombre_completo,
                numero_documento,
                correo,
                clave_hash,
                rol,
                activo,
                cambio_clave,
                intentos_fallidos,
                fecha_registro
            )
            OUTPUT INSERTED.id
            VALUES (
                ?, ?, ?, ?, ?,
                'VACUNADOR', 1, 1, 0,
                SYSDATETIMEOFFSET()
            )
        """, (
            vacunador_id,
            nombre,
            documento,
            correo,
            clave_hash
        ))

        usuario_id = cursor.fetchone()[0]

        # 6. Confirmar ambas inserciones

        conexion.commit()

        return {
            "exito": True,
            "mensaje": "Vacunador y cuenta creados correctamente.",
            "vacunador_id": vacunador_id,
            "usuario_id": usuario_id
        }

    except pyodbc.IntegrityError:

        if conexion is not None:
            conexion.rollback()

        return {
            "exito": False,
            "mensaje": "Los datos presentan un conflicto con las restricciones de la base de datos. Verifique el documento y el correo."
        }

    except Exception as e:

        if conexion is not None:
            conexion.rollback()

        logger.error(
            "Error al crear vacunador: %s",
            type(e).__name__
        )

        return {
            "exito": False,
            "mensaje": "Ocurrió un error al crear el vacunador."
        }

    finally:

        if cursor is not None:
            cursor.close()

        if conexion is not None:
            conexion.close()
