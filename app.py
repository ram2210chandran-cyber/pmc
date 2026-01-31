
from flask import Flask, render_template, request, redirect, url_for, session, send_file, flash
from db_config import get_db_connection
from werkzeug.security import generate_password_hash, check_password_hash
import pandas as pd
import io
import os

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # Change this to a random secret key

# --- Routes ---

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        try:
            student_name = request.form['student_name']
            register_number = request.form['register_number']
            department = request.form['department']
            year = request.form['year']
            cert_type = request.form['cert_type']
            event_name = request.form['event_name']
            organizer = request.form['organizer']
            event_date = request.form['event_date']
            level = request.form['level']
            cert_id = request.form['cert_id']
            position = request.form['position']
            remarks = request.form.get('remarks', '')

            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO certificates (student_name, register_number, department, year_of_study, 
                                          certificate_type, event_name, organizer, event_date, level, certificate_id, position, remarks)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ''', (student_name, register_number, department, year, cert_type, event_name, organizer, event_date, level, cert_id, position, remarks))
            conn.commit()
            cursor.close()
            conn.close()
            flash('Certificate submitted successfully!', 'success')
            return redirect(url_for('home'))
        except Exception as e:
            flash(f'An error occurred: {str(e)}', 'danger')
            return redirect(url_for('submit'))
    
    return render_template('submit.html')

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM admins WHERE username = %s', (username,))
        admin = cursor.fetchone()
        cursor.close()
        conn.close()

        if admin and check_password_hash(admin['password_hash'], password):
            session['admin_id'] = admin['id']
            session['admin_username'] = admin['username']
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid username or password', 'danger')

    return render_template('login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM certificates ORDER BY submission_date DESC')
    certificates = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('dashboard.html', certificates=certificates)

@app.route('/admin/export')
def export_data():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))

    conn = get_db_connection()
    # Read data into pandas DataFrame
    df = pd.read_sql('SELECT * FROM certificates', conn)
    conn.close()

    # Create an in-memory output file for the new Excel file
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Certificates')
    output.seek(0)
    
    return send_file(output, download_name='certificates_data.xlsx', as_attachment=True)

@app.route('/admin/logout')
def logout():
    session.pop('admin_id', None)
    session.pop('admin_username', None)
    return redirect(url_for('admin_login'))

# --- Helper to create initial admin ---
def create_initial_admin():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        # Check if admin exists
        cursor.execute("SELECT * FROM admins WHERE username = 'admin'")
        if not cursor.fetchone():
             # Default password: admin123
            pw_hash = generate_password_hash('admin123')
            cursor.execute("INSERT INTO admins (username, password_hash) VALUES (%s, %s)", ('admin', pw_hash))
            conn.commit()
            print("Initial admin created: admin / admin123")
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Could not create initial admin: {e}")

if __name__ == '__main__':
    create_initial_admin()
    app.run(debug=True)
