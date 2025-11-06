from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


todos = [
    {"done": True, "label": "Sample Todo 1"},
    {"done": True, "label": "Sample Todo 2"}
]

@app.route('/', methods=['GET'])
def home():
    return "<h1>API de Lista de Tareas</h1><p>Usa /todos para ver o modificar las tareas.</p>"


@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos), 200

@app.route('/todos', methods=['POST'])
def add_todo():
    new_todo = request.get_json()
    todos.append(new_todo)
    return jsonify(todos), 200

@app.route('/todos/<int:position>', methods=['DELETE'])
def delete_todo(position):
    try:
        todos.pop(position)
    except IndexError:
        return jsonify({"error": "Posición no válida"}), 400
    return jsonify(todos), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
