import psycopg2
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass


def get_connection():
    url = os.environ.get('DATABASE_URL')
    if url:
        return psycopg2.connect(url)

    dbname = os.environ.get('DB_NAME', 'agrosmart')
    user = os.environ.get('DB_USER', 'postgres')
    password = os.environ.get('DB_PASSWORD', '')
    host = os.environ.get('DB_HOST', 'localhost')
    port = os.environ.get('DB_PORT', '5432')

    return psycopg2.connect(
        dbname='agrosmart',
        user='postgres',
        password='Raj@2004',
        host='localhost',
        port='5432',
    )
