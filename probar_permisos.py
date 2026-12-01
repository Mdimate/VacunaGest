
from getpass import getpass
from database.usuarios import iniciar_sesion
from database.vacunadores import crear_vacunador

print("====== PRUEBA DE PERMISOS ======")

documento = input("Documento del vacunador: ")
clave = getpass("Contraseña del vacunador: ")

sesion = iniciar_sesion(documento, clave)

if not sesion["exito"]:
    print(sesion["mensaje"])
    raise SystemExit

usuario = sesion["usuario"]

if usuario["rol"] != "VACUNADOR":
    print("Esta prueba requiere una cuenta de vacunador.")
    raise SystemExit

print("Rol autenticado:", usuario["rol"])

datos = {
    "nombre_completo": "Prueba Sin Permisos",
    "numero_documento": "9999999905",
    "correo": "permisos.prueba@example.com",
    "clave": getpass("Contraseña temporal de prueba: ")
}

resultado = crear_vacunador(usuario["id"], datos)

print("\n====== RESULTADO ======")
print(resultado["mensaje"])
