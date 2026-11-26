import os
import pyodbc
from dotenv import load_dotenv

load_dotenv()


def obtener_conexion():

    cadena_conexion = (
        f"DRIVER={{{os.getenv('DB_DRIVER')}}};"
        f"SERVER={os.getenv('DB_SERVER')};"
        f"DATABASE={os.getenv('DB_NAME')};"
        f"Trusted_Connection={os.getenv('DB_TRUSTED_CONNECTION')};"
        f"Encrypt={os.getenv('DB_ENCRYPT')};"
        f"TrustServerCertificate={os.getenv('DB_TRUST_SERVER_CERTIFICATE')};"
    )

    conexion = pyodbc.connect(cadena_conexion)

    return conexion
