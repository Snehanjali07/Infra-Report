from flask import Flask, request, jsonify, render_template
from flask_mysqldb import MySQL
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Sneha@07'
app.config['MYSQL_DB'] = 'infra_db'

mysql = MySQL(app)

# -------------------------
# HOME PAGE (HTML)
# -------------------------
@app.route('/')
def home():
    return render_template('index.html')

# -------------------------
# Submit Complaint API
# -------------------------
@app.route('/complaint', methods=['POST'])
def add_complaint():
    data = request.json
    print(data)

    name = data.get('name')
    email = data.get('email')
    issue_type = data.get('type')
    location = data.get('location')
    description = data.get('desc')

    cur = mysql.connection.cursor()
    cur.execute("""
        INSERT INTO complaints (name, email, issue_type, location, description, status)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (name, email, issue_type, location, description, "Pending"))

    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Complaint submitted successfully"})

# -------------------------
# Get Complaints API
# -------------------------
@app.route('/complaints', methods=['GET'])
def get_complaints():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM complaints")
    data = cur.fetchall()
    cur.close()

    result = []
    for row in data:
        result.append({
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "type": row[3],
            "location": row[4],
            "desc": row[5],
            "status": row[6]
        })

    return jsonify(result)

# -------------------------
# RUN SERVER
# -------------------------
if __name__ == '__main__':
    app.run(debug=True)