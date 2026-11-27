from flask import Flask, request, jsonify
from flask_cors import CORS
from database import create_tables, get_db_connection



app = Flask(__name__)
CORS(app)

create_tables()


@app.route("/")
def home():
    return "FreelanceFlow Backend is Running!"


@app.route("/api/clients", methods=["POST"])
def add_client():
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    company = data.get("company")
    phone = data.get("phone")

    if not name:
        return jsonify({"error": "Client name is required"}), 400

    conn = get_db_connection()

    cursor = conn.execute(
        "INSERT INTO clients (name, email, company, phone) VALUES (?, ?, ?, ?)",
        (name, email, company, phone)
    )

    conn.commit()
    client_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "message": "Client added successfully",
        "client_id": client_id
    }), 201

@app.route("/api/clients", methods=["GET"])
def get_clients():
    conn = get_db_connection()

    clients = conn.execute(
        "SELECT * FROM clients"
    ).fetchall()

    conn.close()

    return jsonify([dict(client) for client in clients])

@app.route("/api/projects", methods=["POST"])
def add_project():
    data = request.get_json()

    client_id = data.get("client_id")
    title = data.get("title")
    description = data.get("description")
    budget = data.get("budget", 0)
    deadline = data.get("deadline")

    if not client_id or not title:
        return jsonify({"error": "Client ID and project title are required"}), 400

    conn = get_db_connection()

    cursor = conn.execute(
        """INSERT INTO projects
        (client_id, title, description, budget, deadline)
        VALUES (?, ?, ?, ?, ?)""",
        (client_id, title, description, budget, deadline)
    )

    conn.commit()
    project_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "message": "Project added successfully",
        "project_id": project_id
    }), 201

@app.route("/api/projects", methods=["GET"])
def get_projects():
    conn = get_db_connection()

    projects = conn.execute("""
        SELECT projects.*, clients.name AS client_name
        FROM projects
        LEFT JOIN clients ON projects.client_id = clients.id
    """).fetchall()

    conn.close()

    return jsonify([dict(project) for project in projects])

@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json()

    project_id = data.get("project_id")
    title = data.get("title")
    due_date = data.get("due_date")
    priority = data.get("priority", "medium")

    if not project_id or not title:
        return jsonify({"error": "Project ID and task title are required"}), 400

    conn = get_db_connection()

    cursor = conn.execute(
        """INSERT INTO tasks (project_id, title, due_date, priority)
        VALUES (?, ?, ?, ?)""",
        (project_id, title, due_date, priority)
    )

    conn.commit()
    task_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "message": "Task added successfully",
        "task_id": task_id
    }), 201

@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    conn = get_db_connection()

    tasks = conn.execute("""
        SELECT tasks.*, projects.title AS project_title
        FROM tasks
        LEFT JOIN projects ON tasks.project_id = projects.id
    """).fetchall()

    conn.close()

    return jsonify([dict(task) for task in tasks])

@app.route("/api/payments", methods=["POST"])
def add_payment():
    data = request.get_json()

    project_id = data.get("project_id")
    amount = data.get("amount")
    due_date = data.get("due_date")

    if not project_id or amount is None:
        return jsonify({"error": "Project ID and amount are required"}), 400

    conn = get_db_connection()

    cursor = conn.execute(
        """INSERT INTO payments (project_id, amount, due_date)
        VALUES (?, ?, ?)""",
        (project_id, amount, due_date)
    )

    conn.commit()
    payment_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "message": "Payment recorded successfully",
        "payment_id": payment_id
    }), 201

@app.route("/api/payments", methods=["GET"])
def get_payments():
    conn = get_db_connection()

    payments = conn.execute("""
        SELECT payments.*, projects.title AS project_title
        FROM payments
        LEFT JOIN projects ON payments.project_id = projects.id
    """).fetchall()

    conn.close()

    return jsonify([dict(payment) for payment in payments])

@app.route("/api/tasks/<int:task_id>/status", methods=["PATCH"])
def update_task_status(task_id):
    data = request.get_json()
    status = data.get("status")

    allowed_statuses = ["todo", "in_progress", "completed"]

    if status not in allowed_statuses:
        return jsonify({"error": "Invalid task status"}), 400

    conn = get_db_connection()

    cursor = conn.execute(
        "UPDATE tasks SET status = ? WHERE id = ?",
        (status, task_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({
        "message": "Task status updated successfully",
        "task_id": task_id,
        "status": status
    })

@app.route("/api/projects/<int:project_id>/status", methods=["PATCH"])
def update_project_status(project_id):
    data = request.get_json()
    status = data.get("status")

    allowed_statuses = ["not_started", "in_progress", "completed"]

    if status not in allowed_statuses:
        return jsonify({"error": "Invalid project status"}), 400

    conn = get_db_connection()

    cursor = conn.execute(
        "UPDATE projects SET status = ? WHERE id = ?",
        (status, project_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Project not found"}), 404

    return jsonify({
        "message": "Project status updated successfully",
        "project_id": project_id,
        "status": status
    })

@app.route("/api/payments/<int:payment_id>/status", methods=["PATCH"])
def update_payment_status(payment_id):
    data = request.get_json()
    status = data.get("status")

    allowed_statuses = ["pending", "paid"]

    if status not in allowed_statuses:
        return jsonify({"error": "Invalid payment status"}), 400

    conn = get_db_connection()

    cursor = conn.execute(
        "UPDATE payments SET status = ? WHERE id = ?",
        (status, payment_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Payment not found"}), 404

    return jsonify({
        "message": "Payment status updated successfully",
        "payment_id": payment_id,
        "status": status
    })

@app.route("/api/dashboard", methods=["GET"])
def get_dashboard():
    conn = get_db_connection()

    total_clients = conn.execute(
        "SELECT COUNT(*) FROM clients"
    ).fetchone()[0]

    total_projects = conn.execute(
        "SELECT COUNT(*) FROM projects"
    ).fetchone()[0]

    total_tasks = conn.execute(
        "SELECT COUNT(*) FROM tasks"
    ).fetchone()[0]

    total_payments = conn.execute(
        "SELECT COUNT(*) FROM payments"
    ).fetchone()[0]

    paid_amount = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM payments WHERE status = 'paid'"
    ).fetchone()[0]

    pending_amount = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM payments WHERE status = 'pending'"
    ).fetchone()[0]

    conn.close()

    return jsonify({
        "total_clients": total_clients,
        "total_projects": total_projects,
        "total_tasks": total_tasks,
        "total_payments": total_payments,
        "paid_amount": paid_amount,
        "pending_amount": pending_amount
    })

@app.route("/api/upcoming-deadlines", methods=["GET"])
def get_upcoming_deadlines():
    conn = get_db_connection()

    deadlines = conn.execute("""
        SELECT
            tasks.id,
            tasks.title AS task_title,
            tasks.due_date,
            tasks.status,
            projects.title AS project_title
        FROM tasks
        JOIN projects ON tasks.project_id = projects.id
        WHERE tasks.due_date >= date('now')
          AND tasks.status != 'completed'

        UNION ALL

        SELECT
            projects.id,
            projects.title AS task_title,
            projects.deadline AS due_date,
            projects.status,
            projects.title AS project_title
        FROM projects
        WHERE projects.deadline >= date('now')
          AND projects.status != 'completed'

        ORDER BY due_date ASC
    """).fetchall()

    conn.close()

    return jsonify([dict(deadline) for deadline in deadlines])

if __name__ == "__main__":
    app.run(debug=True)