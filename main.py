from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import mysql.connector

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '23977031Maikh',
    'database': 'control_curso'
}

# --- RUTAS PARA SERVIR LAS INTERFACES ---
@app.route('/')
def index():
    return send_from_directory('.', 'Inicio_sesion.html')

@app.route('/menu.html')
def menu():
    return send_from_directory('.', 'menu.html')

# --- ENDPOINT DE REGISTRO ---
@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    nombre = data.get('nombre')
    email = data.get('email')
    password = data.get('password')

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT id FROM estudiantes WHERE email = %s", (email,))
        if cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({"message": "El correo ya está registrado"}), 400

        cursor.execute(
            "INSERT INTO estudiantes (nombre, email, password) VALUES (%s, %s, %s)",
            (nombre, email, password)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Registro completado con éxito"}), 201

    except mysql.connector.Error as err:
        return jsonify({"message": f"Error de BD: {err}"}), 500

# --- ENDPOINT DE LOGIN Y ASISTENCIA ---
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT id, nombre FROM estudiantes WHERE email = %s AND password = %s", (email, password))
        user = cursor.fetchone()

        if user:
            cursor.execute("INSERT INTO asistencias (estudiante_id) VALUES (%s)", (user['id'],))
            conn.commit()
            cursor.close()
            conn.close()
            return jsonify({
                "message": "Ingreso y asistencia registrada",
                "user": user['nombre'],
                "userId": user['id']
            }), 200
        else:
            cursor.close()
            conn.close()
            return jsonify({"message": "Credenciales incorrectas"}), 401
    except mysql.connector.Error as err:
        return jsonify({"message": f"Error de BD: {err}"}), 500
@app.route('/media/<filename>')
def serve_media(filename):
    return send_from_directory('.', filename, conditional=True)
# --- ENDPOINT PARA GUARDAR LA ACTIVIDAD DE WRITING ---
@app.route('/api/writing', methods=['POST'])
def save_writing():
    data = request.json
    estudiante_id = data.get('estudiante_id')
    contenido = data.get('contenido')

    if not estudiante_id or not contenido:
        return jsonify({"message": "Faltan datos para guardar la respuesta"}), 400

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO respuestas_writing (estudiante_id, contenido) VALUES (%s, %s)",
            (estudiante_id, contenido)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Noticia guardada exitosamente en la base de datos"}), 201
    except mysql.connector.Error as err:
        return jsonify({"message": f"Error de BD: {err}"}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)