from database.usuarios import listar_usuarios

print("===== PRUEBA DE CONSULTA DE USUARIOS =====")

usuario_id = int(input("ID del administrador: "))

resultado = listar_usuarios(usuario_id)

if resultado["exito"]:
    print("Consulta exitosa")
    print("Total usuarios:", len(resultado["usuarios"]))
else:
    print(resultado["mensaje"])