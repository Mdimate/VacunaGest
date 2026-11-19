from database.pacientes import registrar_paciente

# Datos completamente ficticios para pruebas
paciente = {
    "tipo_documento": "CC",
    "numero_documento": "TEST0001",
    "nombre_completo": "Paciente Ficticio Prueba",
    "fecha_nacimiento": "2000-05-15",
    "sexo": "Femenino",
    "genero": "Mujer",
    "nacionalidad": "Colombiana",
    "regimen": "Contributivo",
    "eapb": "EAPB Ficticia",
    "tipo_prioridad": "Población general",
    "telefono_1": "3000000000",
    "telefono_2": None,
    "direccion": "Dirección ficticia 123",
    "barrio": "Barrio de prueba",
    "localidad": "Suba"
}

resultado = registrar_paciente(paciente)

print("\n===== RESULTADO DEL REGISTRO =====")
print(resultado)
