
from getpass import getpass
from database.usuarios import iniciar_sesion
from database.vacunadores import crear_vacunador

print("====== PRUEBA DE ROLLBACK ======")

documento = input("Documento del administrador: ")
clave = getpass("Contraseña del administrador: ")

sesion = iniciar_sesion(documento, clave)

if not sesion["exito"]:
    print(sesion["mensaje"])
    raise SystemExit

usuario = sesion["usuario"]

if usuario["rol"] != "ADMINISTRADOR" or usuario["cambio_clave"]:
    print("No tiene permisos.")
    raise SystemExit

datos = {
    "nombre_completo": "Vacunador Prueba Rollback",
    "numero_documento": usuario["numero_documento"],
    "correo": "rollback.prueba@example.com",
    "clave": getpass("Contraseña temporal de prueba: ")
}

resultado = crear_vacunador(usuario["id"], datos)

print("\n====== RESULTADO ======")
print(resultado["mensaje"])
