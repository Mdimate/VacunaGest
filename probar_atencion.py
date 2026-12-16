from datetime import date
from pprint import pprint
from database.atenciones import registrar_atencion

usuario_id = 4

paciente = {
    "tipo_documento": "Cédula de ciudadanía",
    "numero_documento": "9999999911",
    "nombre_completo": "Paciente Ficticio Integral",
    "fecha_nacimiento": date(1998, 5, 15),
    "sexo": "Femenino",
    "genero": "Femenino",
    "nacionalidad": "Colombiana",
    "regimen": "Contributivo",
    "eapb": "EAPB de prueba",
    "tipo_prioridad": "Ninguna",
    "telefono_1": "3000000000",
    "telefono_2": None,
    "direccion": "Dirección ficticia",
    "barrio": "Barrio de prueba",
    "localidad": "Suba"
}

jornada = {
    "nombre_jornada": "Jornada de prueba integral",
    "localidad_jornada": "Suba",
    "fecha_jornada": date.today(),
    "codigo_predio": "PRUEBA002"
}

vacunas = [
    {
        "biologico_id": 18,
        "tipo_dosis": "Primera",
        "fecha_aplicacion": date.today(),
        "observaciones": "Aplicación ficticia de prueba"
    },
    {
        "biologico_id": 2,
        "tipo_dosis": "Primera",
        "fecha_aplicacion": date.today(),
        "observaciones": "Aplicación ficticia de prueba"
    }
]

resultado = registrar_atencion(
    usuario_id,
    paciente,
    jornada,
    vacunas
)

print("===== PRUEBA DE ATENCIÓN INTEGRAL =====")

pprint(resultado)