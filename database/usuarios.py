
import pyodbc
from argon2 import PasswordHasher
from database.conexion import obtener_conexion
from argon2.exceptions import VerifyMismatchError

ph = PasswordHasher()


def crear_usuario(datos):
    conexion = None
    cursor = None

    try:
        rol = datos["rol"].strip().upper()
        documento = datos["numero_documento"].strip()
        clave = datos["clave"]
        vacunador_id = datos.get("vacunador_id")

        if rol not in ("ADMINISTRADOR", "SUPERVISOR", "VACUNADOR"):
            return {
                "exito": False,
                "mensaje": "Rol no válido."
            }

        if not documento.isascii() or not documento.isdigit() or len(documento) > 40:
            return {
                "exito": False,
                "mensaje": "Número de documento no válido."
            }

        if len(clave) < 12 or clave == documento:
            return {
                "exito": False,
                "mensaje": "La contraseña no cumple los requisitos de seguridad."
            }

        if rol == "VACUNADOR" and vacunador_id is None:
            return {
                "exito": False,
                "mensaje": "Debe asociar un vacunador."
            }

        clave_hash = ph.hash(clave)

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        consulta = """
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
            VALUES (?, ?, ?, ?, ?, ?, 1, 1, 0, SYSDATETIME());
        """

        valores = (
            vacunador_id,
            datos["nombre_completo"].strip(),
            documento,
            datos["correo"].strip(),
            clave_hash,
            rol
        )

        cursor.execute(consulta, valores)

        usuario_id = cursor.fetchone()[0]

        conexion.commit()

        return {
            "exito": True,
            "mensaje": "Usuario creado correctamente.",
            "usuario_id": usuario_id
        }

    except pyodbc.IntegrityError:
        if conexion is not None:
            conexion.rollback()

        return {
            "exito": False,
            "mensaje": "El usuario está duplicado o incumple una restricción."
        }

    except Exception:
        if conexion is not None:
            conexion.rollback()

        return {
            "exito": False,
            "mensaje": "No se pudo crear el usuario."
        }

    finally:
        if cursor is not None:
            cursor.close()

        if conexion is not None:
            conexion.close()

def iniciar_sesion(documento, clave):
    conexion = None
    cursor = None

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        consulta = """
            SELECT
                id,
                vacunador_id,
                nombre_completo,
                numero_documento,
                clave_hash,
                rol,
                activo,
                cambio_clave,
                intentos_fallidos,
                CASE
                    WHEN bloqueado_hasta > SYSDATETIME()
                    THEN 1 ELSE 0
                END AS bloqueado
            FROM dbo.usuarios_sistema
            WHERE numero_documento = ?;
        """

        cursor.execute(consulta, (documento.strip(),))
        usuario = cursor.fetchone()

        mensaje_error = "Documento o contraseña incorrectos."

        if usuario is None or not usuario.activo:
            return {
                "exito": False,
                "mensaje": mensaje_error
            }

        if usuario.bloqueado:
            return {
                "exito": False,
                "mensaje": "Cuenta bloqueada temporalmente."
            }

        try:
            ph.verify(usuario.clave_hash, clave)

        except VerifyMismatchError:

            cursor.execute("""
                UPDATE dbo.usuarios_sistema
                SET intentos_fallidos =
                    CASE
                        WHEN intentos_fallidos >= 4
                        THEN 0
                        ELSE intentos_fallidos + 1
                    END,
                    bloqueado_hasta =
                    CASE
                        WHEN intentos_fallidos >= 4
                        THEN DATEADD(MINUTE, 15, SYSDATETIME())
                        ELSE NULL
                    END
                WHERE id = ?;
            """, (usuario.id,))

            conexion.commit()

            return {
                "exito": False,
                "mensaje": mensaje_error
            }

        cursor.execute("""
            UPDATE dbo.usuarios_sistema
            SET intentos_fallidos = 0,
                bloqueado_hasta = NULL,
                ultimo_acceso = SYSDATETIME()
            WHERE id = ?;
        """, (usuario.id,))

        conexion.commit()

        return {
            "exito": True,
            "mensaje": "Inicio de sesión exitoso.",
            "usuario": {
                "id": usuario.id,
                "vacunador_id": usuario.vacunador_id,
                "nombre_completo": usuario.nombre_completo,
                "numero_documento": usuario.numero_documento,
                "rol": usuario.rol,
                "cambio_clave": bool(usuario.cambio_clave)
            }
        }

    except Exception:

        if conexion is not None:
            conexion.rollback()

        return {
            "exito": False,
            "mensaje": "No se pudo iniciar sesión."
        }

    finally:

        if cursor is not None:
            cursor.close()

        if conexion is not None:
            conexion.close()

def cambiar_clave(usuario_id, clave_actual, nueva_clave):
    conexion = None
    cursor = None

    try:
        if len(nueva_clave) < 12:
            return {
                "exito": False,
                "mensaje": "La contraseña debe tener mínimo 12 caracteres."
            }

        if clave_actual == nueva_clave:
            return {
                "exito": False,
                "mensaje": "La nueva contraseña debe ser diferente."
            }

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT clave_hash, numero_documento
            FROM dbo.usuarios_sistema
            WHERE id = ? AND activo = 1;
        """, (usuario_id,))

        usuario = cursor.fetchone()

        if usuario is None:
            return {
                "exito": False,
                "mensaje": "Usuario no disponible."
            }

        try:
            ph.verify(usuario.clave_hash, clave_actual)

        except VerifyMismatchError:
            return {
                "exito": False,
                "mensaje": "La contraseña actual es incorrecta."
            }

        if nueva_clave == usuario.numero_documento:
            return {
                "exito": False,
                "mensaje": "No puedes utilizar tu documento como contraseña."
            }

        nuevo_hash = ph.hash(nueva_clave)

        cursor.execute("""
            UPDATE dbo.usuarios_sistema
            SET clave_hash = ?,
                cambio_clave = 0,
                intentos_fallidos = 0,
                bloqueado_hasta = NULL
            WHERE id = ?
                AND activo = 1
                AND clave_hash = ?;
        """, (nuevo_hash, usuario_id, usuario.clave_hash))

        if cursor.rowcount != 1:
            conexion.rollback()

            return {
                "exito": False,
                "mensaje": "No se pudo actualizar la contraseña."
            }

        conexion.commit()

        return {
            "exito": True,
            "mensaje": "Contraseña actualizada correctamente."
        }

    except Exception:

        if conexion is not None:
            conexion.rollback()

        return {
            "exito": False,
            "mensaje": "Error al cambiar la contraseña."
        }

    finally:

        if cursor is not None:
            cursor.close()

        if conexion is not None:
            conexion.close()


def listar_usuarios(usuario_id):

    conexion = None
    cursor = None

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT rol, activo, cambio_clave
            FROM dbo.usuarios_sistema
            WHERE id = ?;
        """, (usuario_id,))

        solicitante = cursor.fetchone()

        if (
            solicitante is None
            or not solicitante.activo
            or solicitante.cambio_clave
            or solicitante.rol.strip().upper() != "ADMINISTRADOR"
        ):
            return {
                "exito": False,
                "mensaje": "No tienes permisos para consultar usuarios."
            }

        consulta = """
            SELECT
                id,
                numero_documento,
                nombre_completo,
                correo,
                rol,
                activo,
                cambio_clave,
                CONVERT(VARCHAR(40), fecha_registro, 127) AS fecha_registro,
                CONVERT(VARCHAR(40), ultimo_acceso, 127) AS ultimo_acceso
            FROM dbo.usuarios_sistema
            ORDER BY nombre_completo;
        """

        cursor.execute(consulta)

        columnas = [
            columna[0]
            for columna in cursor.description
        ]

        usuarios = [
            dict(zip(columnas, fila))
            for fila in cursor.fetchall()
        ]

        return {
            "exito": True,
            "usuarios": usuarios
        }

    except Exception as e:

        print(f"ERROR AL LISTAR USUARIOS: {type(e).__name__}: {e}")

        return {
            "exito": False,
            "mensaje": "No se pudieron consultar los usuarios."
        }

    finally:

        if cursor is not None:
            cursor.close()

        if conexion is not None:
            conexion.close()
