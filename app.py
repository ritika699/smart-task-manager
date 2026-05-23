from flask import Flask, render_template, request, jsonify
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="taskmanager"
)
cursor = db.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    status VARCHAR(50) DEFAULT 'pending'
)''')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    return jsonify([{'id': t[0], 'title': t[1], 'description': t[2], 'status': t[3]} for t in tasks])

@app.route('/api/tasks', methods=['POST'])
def add_task():
    data = request.json
    cursor.execute("INSERT INTO tasks (title, description) VALUES (%s, %s)",
                   (data['title'], data['description']))
    db.commit()
    return jsonify({'message': 'Task added successfully!'})

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.json
    cursor.execute("UPDATE tasks SET title=%s, description=%s, status=%s WHERE id=%s",
                   (data['title'], data['description'], data['status'], task_id))
    db.commit()
    return jsonify({'message': 'Task updated successfully!'})

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    cursor.execute("DELETE FROM tasks WHERE id=%s", (task_id,))
    db.commit()
    return jsonify({'message': 'Task deleted successfully!'})

if __name__ == '__main__':
    app.run(debug=True)