from flask import Flask, request, jsonify
from flask_cors import CORS
import MySQLdb  # Make sure to install this package: pip install flask-mysqldb

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Function to get a database connection
def get_db_connection():
    # Update these with your MySQL database connection details
    conn = MySQLdb.connect(
        host='localhost',          # Database host
        user='root',      # Database username
        password='Sudeepa@05',  # Database password
        database='contact_manager'   # Database name
    )
    return conn

@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    # Validate input
    if not email or not password:
        return jsonify({"message": "Email and password are required!"}), 400

    try:
        # Insert into the database
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check if the email already exists
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        existing_user = cursor.fetchone()
        if existing_user:
            return jsonify({"message": "Email already exists!"}), 400

        cursor.execute("INSERT INTO users (email, password) VALUES (%s, %s)", (email, password))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Signup successful!"}), 201
    except Exception as e:
        return jsonify({"message": f"Error: {str(e)}"}), 500

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"message": "Email and password are required!"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email = %s AND password = %s", (email, password))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user:
            return jsonify({"message": "Login successful!", "user": {"email": email}}), 200
        else:
            return jsonify({"message": "Invalid email or password!"}), 401
    except Exception as e:
        return jsonify({"message": f"Error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True)

