from flask import Flask, request, jsonify, render_template_string
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
DB_NAME = 'database.db'

# --- 1. INICIALIZAR DB ---
def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute('CREATE TABLE IF NOT EXISTS usuarios (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT UNIQUE, password_hash TEXT)')
    conn.close()

# --- 2. RUTAS ---

@app.route('/')
def home():
    return "<h1>Servidor Flask Activo</h1><p>Ir a <a href='/tareas'>/tareas</a></p>"

@app.route('/tareas')
def tareas():
    return "<h1>Bienvenido al Panel de Tareas</h1><p>Acceso verificado para Carlina Pasini.</p>"

@app.route('/registro', methods=['POST'])
def registro():
    datos = request.get_json()
    usuario = datos.get('usuario')
    pw = datos.get('contrasena')
    
    hash_pw = generate_password_hash(pw)
    try:
        conn = sqlite3.connect(DB_NAME)
        conn.execute('INSERT INTO usuarios (nombre, password_hash) VALUES (?, ?)', (usuario, hash_pw))
        conn.commit()
        conn.close()
        return jsonify({"mensaje": "Usuario registrado"}), 201
    except:
        return jsonify({"error": "El usuario ya existe"}), 400

@app.route('/login', methods=['POST'])
def login():
    datos = request.get_json()
    usuario = datos.get('usuario')
    pw = datos.get('contrasena')

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT password_hash FROM usuarios WHERE nombre = ?', (usuario,))
    resultado = cursor.fetchone()
    conn.close()

    if resultado and check_password_hash(resultado[0], pw):
        return jsonify({"mensaje": f"Bienvenido {usuario}, inicio de sesion exitoso"}), 200
    else:
        return jsonify({"error": "Credenciales incorrectas"}), 401

if __name__ == '__main__':
    init_db()
    print("Servidor corriendo en http://127.0.0.1:5000")
    app.run(debug=True, port=5000)