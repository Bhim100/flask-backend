from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '1234'
app.config['MYSQL_DB'] = 'my_flutter_db'

mysql = MySQL(app)


@app.route('/submit', methods=['POST'])
def submit():
    data = request.get_json()

    name = data.get('name')
    email = data.get('email')
    phone = data.get('phone')
    dob = data.get('dob')
    gender = data.get('gender')

    if not all([name, email, phone, dob, gender]):
        return jsonify({'error': 'Missing fields'}), 400

    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO records (name, email, phone, dob, gender) VALUES (%s, %s, %s, %s, %s)",
        (name, email, phone, dob, gender)
    )
    mysql.connection.commit()
    cur.close()

    return jsonify({'message': 'Record saved!'}), 200


@app.route('/records', methods=['GET'])
def records():
    cur = mysql.connection.cursor()
    cur.execute("SELECT id, name, email, phone, dob, gender FROM records")
    rows = cur.fetchall()
    cur.close()

    results = []
    for row in rows:
        results.append({
            'id': row[0],
            'name': row[1],
            'email': row[2],
            'phone': row[3],
            'dob': row[4],
            'gender': row[5]
        })

    return jsonify(results), 200

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0')
