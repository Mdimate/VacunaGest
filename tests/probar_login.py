
from getpass import getpass
from database.usuarios import iniciar_sesion

print("===== INICIO DE SESION - VACUNAGEST =====")

documento = input("Numero de documento: ").strip()
clave = getpass("Contrasena: ")

resultado = iniciar_sesion(documento, clave)

print("\n===== RESULTADO =====")
print(resultado["mensaje"])

if resultado["exito"]:
    usuario = resultado["usuario"]

    print("ID:", usuario["id"])
    print("Nombre:", usuario["nombre_completo"])
    print("Rol:", usuario["rol"])
    print("Cambio de clave:", usuario["cambio_clave"])
                  