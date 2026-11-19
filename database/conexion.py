import os 
import psycopg2

from dotenv import load_dotenv

load_dotenv()

def obtener_conexion():
    conexion = psycopg2.connect(
        host = os.getenv("DB_HOST","localhost"), 
        port = os.getenv("DB_PORT","5432"),
        dbname = os.getenv("DB_NAME","vacunagest_db"),
        user = os.environ["DB_USER"], 
        password=os.environ["DB_PASSWORD"]
    )

    return conexion