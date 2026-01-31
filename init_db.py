
import mysql.connector
from db_config import get_db_connection

def init_db():
    # Connect to MySQL server (without selecting DB first to ensure it exists)
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root'
    )
    cursor = conn.cursor()
    
    # Read schema
    with open('schema.sql', 'r') as f:
        schema = f.read()
    
    # Execute schema commands
    # Split by semicolon to execute individually as some drivers don't support multi-statement
    commands = schema.split(';')
    for command in commands:
        if command.strip():
            try:
                cursor.execute(command)
                conn.commit()
            except Exception as e:
                print(f"Error executing command: {command[:50]}... -> {e}")
                
    print("Database initialized successfully.")
    cursor.close()
    conn.close()

    # Create initial admin using app logic
    # We can just import the function from app.py or replicate it here. 
    # But app.py has a main block that calls create_initial_admin, so running app.py is enough usually.
    # However, let's explicitly do it here to be sure.
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM admins WHERE username = 'admin'")
        if not cursor.fetchone():
            from werkzeug.security import generate_password_hash
            pw_hash = generate_password_hash('admin123')
            cursor.execute("INSERT INTO admins (username, password_hash) VALUES (%s, %s)", ('admin', pw_hash))
            conn.commit()
            print("Initial admin created: admin / admin123")
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Error creating admin: {e}")

if __name__ == '__main__':
    init_db()
