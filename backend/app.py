from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)

# ENABLE CORS
CORS(app)

# MYSQL CONNECTION
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Pass@123",
    database="service_app"
)

cursor = db.cursor(dictionary=True)

# HOME ROUTE
@app.route('/')
def home():
    return "Backend Running Successfully"


# =========================
# REGISTER USER
# =========================
@app.route('/register-user', methods=['POST'])
def register_user():

    try:

        data = request.get_json()

        print("USER DATA =", data)

        # CHECK EMAIL EXISTS
        check_sql = "SELECT * FROM users WHERE email=%s"
        cursor.execute(check_sql, (data['email'],))

        existing = cursor.fetchone()

        if existing:
            return jsonify({
                "success": False,
                "error": "Email already registered"
            }), 400

        sql = """
        INSERT INTO users(name,email,password)
        VALUES(%s,%s,%s)
        """

        values = (
            data['name'],
            data['email'],
            data['password']
        )

        cursor.execute(sql, values)
        db.commit()

        return jsonify({
            "success": True,
            "message": "User Registered Successfully"
        })

    except Exception as e:

        print("USER ERROR =", str(e))

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# =========================
# LOGIN USER
# =========================
@app.route('/login-user', methods=['POST'])
def login_user():

    try:

        data = request.get_json()

        email = data['email']
        password = data['password']

        sql = """
        SELECT * FROM users
        WHERE email=%s AND password=%s
        """

        values = (email, password)

        cursor.execute(sql, values)

        user = cursor.fetchone()

        print("USER =", user)

        if user:

            return jsonify({
                "success": True,
                "message": "Login Successful",
                "user": {
                    "id": user['id'],
                    "name": user['name'],
                    "email": user['email']
                }
            })

        else:

            return jsonify({
                "success": False,
                "error": "Invalid Email or Password"
            }), 401

    except Exception as e:

        print("LOGIN ERROR =", str(e))

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# =========================
# REGISTER PROVIDER
# =========================
@app.route('/register-provider', methods=['POST'])
def register_provider():

    try:

        data = request.get_json()

        print("PROVIDER DATA =", data)

        # CHECK EMAIL EXISTS
        check_sql = "SELECT * FROM providers WHERE email=%s"
        cursor.execute(check_sql, (data['email'],))

        existing = cursor.fetchone()

        if existing:
            return jsonify({
                "success": False,
                "error": "Email already registered"
            }), 400

        sql = """
        INSERT INTO providers(name,email,service,password)
        VALUES(%s,%s,%s,%s)
        """

        values = (
            data['name'],
            data['email'],
            data['service'],
            data['password']
        )

        cursor.execute(sql, values)
        db.commit()

        return jsonify({
            "success": True,
            "message": "Provider Registered Successfully"
        })

    except Exception as e:

        print("PROVIDER ERROR =", str(e))

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# =========================
# LOGIN PROVIDER
# =========================
@app.route('/login-provider', methods=['POST'])
def login_provider():

    try:

        data = request.get_json()

        print("LOGIN DATA =", data)

        email = data['email']
        password = data['password']

        sql = """
        SELECT * FROM providers
        WHERE email=%s AND password=%s
        """

        values = (email, password)

        cursor.execute(sql, values)

        user = cursor.fetchone()

        print("MYSQL RESULT =", user)

        if user:

            return jsonify({
                "success": True,
                "message": "Login Successful",
                "user": {
                    "id": user['id'],
                    "name": user['name'],
                    "email": user['email'],
                    "service": user['service']
                }
            })

        return jsonify({
            "success": False,
            "error": "Invalid Email or Password"
        }), 401

    except Exception as e:

        print("LOGIN ERROR =", str(e))

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# =========================
# RUN SERVER
# =========================
if __name__ == '__main__':
    app.run(debug=True)