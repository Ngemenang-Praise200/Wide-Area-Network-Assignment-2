from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Database connection
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create tables
def create_tables():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            position TEXT,
            status TEXT,
            salary REAL
        )
    """)

    conn.commit()
    conn.close()

create_tables()

# Add new employee
@app.route('/add_employee', methods=['POST'])
def add_employee():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO employees (name, position, status, salary)
        VALUES (?, ?, ?, ?)
    """, (data['name'], data['position'], data['status'], data['salary']))

    conn.commit()
    conn.close()

    return jsonify({"message": "Employee added successfully"}), 201

# View all employees
@app.route('/employees', methods=['GET'])
def get_employees():
    conn = get_db_connection()
    employees = conn.execute("SELECT * FROM employees").fetchall()
    conn.close()

    return jsonify([dict(emp) for emp in employees])

# Update payroll
@app.route('/update_salary/<int:id>', methods=['PUT'])
def update_salary(id):
    data = request.json
    conn = get_db_connection()
    conn.execute("UPDATE employees SET salary=? WHERE id=?",
                 (data['salary'], id))
    conn.commit()
    conn.close()

    return jsonify({"message": "Salary updated successfully"})

# Delete employee
@app.route('/delete_employee/<int:id>', methods=['DELETE'])
def delete_employee(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM employees WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Employee deleted successfully"})

if __name__ == '__main__':
    app.run(debug=True)