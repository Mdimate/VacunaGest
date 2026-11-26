
from datetime import date
from database.pacientes import registrar_paciente

datos = {
    "tipo_documento": "CC",
    "numero_documento": "TEST0001",
    "nombre_completo": "Paciente Ficticio",
    "fecha_nacimiento": date(2000, 5, 15),
    "sexo": "Femenino",
    "genero": "Femenino",
    "nacionalidad": "Colombiana",
    "regimen": "Contributivo",
    "eapb": "EPS DE PRUEBA",
    "tipo_prioridad": "Ninguna",
    "telefono_1": "3000000000",
    "telefono_2": None,
    "direccion": "Direccion ficticia",
    "barrio": "Barrio de prueba",
    "localidad": "Suba"
}

resultado = registrar_paciente(datos)

print("\n===== RESULTADO DEL REGISTRO =====")
print(resultado)
