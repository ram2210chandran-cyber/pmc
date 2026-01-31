
import mysql.connector
from db_config import get_db_connection

def update_schema():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check if column exists
        cursor.execute("SHOW COLUMNS FROM certificates LIKE 'position'")
        result = cursor.fetchone()
        
        if not result:
            print("Adding 'position' column to certificates table...")
            cursor.execute("ALTER TABLE certificates ADD COLUMN position VARCHAR(50) DEFAULT 'Participation' AFTER certificate_id")
            conn.commit()
            print("Column added successfully.")
        else:
            print("'position' column already exists.")
            
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Error updating schema: {e}")

if __name__ == '__main__':
    update_schema()
