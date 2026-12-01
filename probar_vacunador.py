
from getpass import getpass
from database.vacunadores import crear_vacunador
from database.usuarios import iniciar_sesion

print("====== PRUEBA DE CREACIÓN DE VACUNADOR ======")

# Autenticar al administrador

documento = input("Documento del administrador: ")
clave = getpass("Contraseña del administrador: ")

sesion = iniciar_sesion(documento, clave)

if not sesion["exito"]:
    print(sesion["mensaje"])
    raise SystemExit

usuario = sesion["usuario"]

if usuario["rol"] != "ADMINISTRADOR" or usuario["cambio_clave"]:
    print("No tiene permisos para realizar esta operación.")
    raise SystemExit

# Datos ficticios del vacunador

datos = {
    "nombre_completo": "Vacunador de Prueba",
    "numero_documento": "9999999903",
    "correo": "vacunador.prueba@example.com",
    "clave": getpass("Contraseña temporal del vacunador: ")
}

# Ejecutar la función

resultado = crear_vacunador(usuario["id"], datos)

print("\n====== RESULTADO ======")
print(resultado["mensaje"])

if resultado["exito"]:
    print("ID vacunador:", resultado["vacunador_id"])
    print("ID usuario:", resultado["usuario_id"])
