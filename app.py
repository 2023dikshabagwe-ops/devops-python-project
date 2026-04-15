from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {"id": 1, "name": "John"},
    {"id": 2, "name": "Alice"}
]

@app.route('/')
def home():
    return "Student API Running"

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()
    new_student = {
        "id": len(students) + 1,
        "name": data['name']
    }
    students.append(new_student)
    return jsonify(new_student), 201

if __name__ == '__main__':
    app.run()