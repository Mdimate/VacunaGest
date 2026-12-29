
from getpass import getpass
from database.usuarios import crear_usuario

print("===== CREAR ADMINISTRADOR DE VACUNAGEST =====")

nombre = input("Nombre completo: ").strip()
documento = input("Numero de documento: ").strip()
correo = input("Correo electronico: ").strip()

clave = getpass("Contrasena: ")
confirmar_clave = getpass("Confirmar contrasena: ")

if clave != confirmar_clave:
    print("ERROR: Las contrasenas no coinciden.")

elif not nombre or not documento or not correo:
    print("ERROR: Todos los campos son obligatorios.")

else:
    datos = {
        "vacunador_id": None,
        "nombre_completo": nombre,
        "numero_documento": documento,
        "correo": correo,
        "clave": clave,
        "rol": "ADMINISTRADOR"
    }

    resultado = crear_usuario(datos)

    print("\n===== RESULTADO =====")
    print(resultado)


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
