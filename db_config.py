
import mysql.connector
import os

def get_db_connection():
    # Check if we are running in a Vercel environment or local
    # It's best to always use environment variables for production credentials
    
    # If DB_HOST is set, use it. Otherwise default to localhost (for local dev if envs not set)
    host = os.getenv('DB_HOST', 'localhost')
    user = os.getenv('DB_USER', 'root')
    password = os.getenv('DB_PASSWORD', 'root')
    database = os.getenv('DB_NAME', 'web')
    port = int(os.getenv('DB_PORT', 3306))
    
    return mysql.connector.connect(
        host=host,
        user=user,
        password=password,
        database=database,
        port=port
    )
