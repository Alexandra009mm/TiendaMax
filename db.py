import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine


# 1. Cargar variables del .env
load_dotenv()

db_user = os.getenv("POSTGRES_USER")
db_password = os.getenv("POSTGRES_PASSWORD")
db_name = os.getenv("POSTGRES_DB")
db_host = "localhost"  # Cambia a os.getenv("DB_HOST") si Python corre dentro de Docker
db_port = os.getenv("DB_PORT")

# 2. Crear la URL de conexión para SQLAlchemy
url_conexion = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"

try:
    # 3. Crear el motor de conexión
    engine = create_engine(url_conexion)

    # 4. Escribir tu consulta SQL
    query = "SELECT * FROM ;"

    # 5. Extraer los datos directamente a un DataFrame
    df = pd.read_sql(query, con=engine, index_col='clan_id')

    # 6. Mostrar el DataFrame
    print("¡Datos extraídos con éxito!")
    print(df[['first_name', 'last_name', 'email', 'role']])

except Exception as e:
    print("Error al extraer el DataFrame:", e)


