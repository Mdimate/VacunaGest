from database.biologicos import listar_biologicos

resultado = listar_biologicos()

if resultado["exito"]:

    print("===== CATÁLOGO DE BIOLÓGICOS =====\n")

    for biologico in resultado["biologicos"]:
        print(
            f'{biologico["id"]} - '
            f'{biologico["nombre_biologico"]}'
        )

    print(
        f'\nTotal de biológicos: '
        f'{len(resultado["biologicos"])}'
    )

else:
    print(resultado["mensaje"])