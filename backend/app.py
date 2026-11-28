
import os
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
    try:
        cursor = conn.execute(
            """INSERT INTO clients (name, email, company, phone)
               VALUES (%s, %s, %s, %s) RETURNING id""",
            (name, email, company, phone)
        )
        client_id = cursor.fetchone()["id"]
        conn.commit()
    finally:
        conn.close()

    return jsonify({
        "message": "Client added successfully",
        "client_id": client_id
    }), 201


@app.route("/api/clients", methods=["GET"])
def get_clients():
    conn = get_db_connection()
    try:
        clients = conn.execute("SELECT * FROM clients").fetchall()
    finally:
        conn.close()

    return jsonify(clients)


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
    try:
        cursor = conn.execute(
            """INSERT INTO projects
               (client_id, title, description, budget, deadline)
               VALUES (%s, %s, %s, %s, %s) RETURNING id""",
            (client_id, title, description, budget, deadline)
        )
        project_id = cursor.fetchone()["id"]
        conn.commit()
    finally:
        conn.close()

    return jsonify({
        "message": "Project added successfully",
        "project_id": project_id
    }), 201


@app.route("/api/projects", methods=["GET"])
def get_projects():
    conn = get_db_connection()
    try:
        projects = conn.execute("""
            SELECT projects.*, clients.name AS client_name
            FROM projects
            LEFT JOIN clients ON projects.client_id = clients.id
        """).fetchall()
    finally:
        conn.close()

    return jsonify(projects)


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
    try:
        cursor = conn.execute(
            """INSERT INTO tasks (project_id, title, due_date, priority)
               VALUES (%s, %s, %s, %s) RETURNING id""",
            (project_id, title, due_date, priority)
        )
        task_id = cursor.fetchone()["id"]
        conn.commit()
    finally:
        conn.close()

    return jsonify({
        "message": "Task added successfully",
        "task_id": task_id
    }), 201


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    conn = get_db_connection()
    try:
        tasks = conn.execute("""
            SELECT tasks.*, projects.title AS project_title
            FROM tasks
            LEFT JOIN projects ON tasks.project_id = projects.id
        """).fetchall()
    finally:
        conn.close()

    return jsonify(tasks)


@app.route("/api/payments", methods=["POST"])
def add_payment():
    data = request.get_json()

    project_id = data.get("project_id")
    amount = data.get("amount")
    due_date = data.get("due_date")

    if not project_id or amount is None:
        return jsonify({"error": "Project ID and amount are required"}), 400

    conn = get_db_connection()
    try:
        cursor = conn.execute(
            """INSERT INTO payments (project_id, amount, due_date)
               VALUES (%s, %s, %s) RETURNING id""",
            (project_id, amount, due_date)
        )
        payment_id = cursor.fetchone()["id"]
        conn.commit()
    finally:
        conn.close()

    return jsonify({
        "message": "Payment recorded successfully",
        "payment_id": payment_id
    }), 201


@app.route("/api/payments", methods=["GET"])
def get_payments():
    conn = get_db_connection()
    try:
        payments = conn.execute("""
            SELECT payments.*, projects.title AS project_title
            FROM payments
            LEFT JOIN projects ON payments.project_id = projects.id
        """).fetchall()
    finally:
        conn.close()

    return jsonify(payments)


@app.route("/api/tasks/<int:task_id>/status", methods=["PATCH"])
def update_task_status(task_id):
    data = request.get_json()
    status = data.get("status")

    allowed_statuses = ["todo", "in_progress", "completed"]

    if status not in allowed_statuses:
        return jsonify({"error": "Invalid task status"}), 400

    conn = get_db_connection()
    try:
        cursor = conn.execute(
            "UPDATE tasks SET status = %s WHERE id = %s",
            (status, task_id)
        )
        conn.commit()
        updated = cursor.rowcount
    finally:
        conn.close()

    if updated == 0:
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
    try:
        cursor = conn.execute(
            "UPDATE projects SET status = %s WHERE id = %s",
            (status, project_id)
        )
        conn.commit()
        updated = cursor.rowcount
    finally:
        conn.close()

    if updated == 0:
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
    try:
        cursor = conn.execute(
            "UPDATE payments SET status = %s WHERE id = %s",
            (status, payment_id)
        )
        conn.commit()
        updated = cursor.rowcount
    finally:
        conn.close()

    if updated == 0:
        return jsonify({"error": "Payment not found"}), 404

    return jsonify({
        "message": "Payment status updated successfully",
        "payment_id": payment_id,
        "status": status
    })


@app.route("/api/dashboard", methods=["GET"])
def get_dashboard():
    conn = get_db_connection()
    try:
        total_clients = conn.execute(
            "SELECT COUNT(*) AS total FROM clients"
        ).fetchone()["total"]

        total_projects = conn.execute(
            "SELECT COUNT(*) AS total FROM projects"
        ).fetchone()["total"]

        total_tasks = conn.execute(
            "SELECT COUNT(*) AS total FROM tasks"
        ).fetchone()["total"]

        total_payments = conn.execute(
            "SELECT COUNT(*) AS total FROM payments"
        ).fetchone()["total"]

        paid_amount = conn.execute(
            "SELECT COALESCE(SUM(amount), 0) AS total FROM payments WHERE status = 'paid'"
        ).fetchone()["total"]

        pending_amount = conn.execute(
            "SELECT COALESCE(SUM(amount), 0) AS total FROM payments WHERE status = 'pending'"
        ).fetchone()["total"]
    finally:
        conn.close()

    return jsonify({
        "total_clients": total_clients,
        "total_projects": total_projects,
        "total_tasks": total_tasks,
        "total_payments": total_payments,
        "paid_amount": float(paid_amount),
        "pending_amount": float(pending_amount)
    })


@app.route("/api/upcoming-deadlines", methods=["GET"])
def get_upcoming_deadlines():
    conn = get_db_connection()
    try:
        deadlines = conn.execute("""
            SELECT
                tasks.id,
                tasks.title AS task_title,
                tasks.due_date,
                tasks.status,
                projects.title AS project_title
            FROM tasks
            JOIN projects ON tasks.project_id = projects.id
            WHERE tasks.due_date >= CURRENT_DATE::text
              AND tasks.status != 'completed'

            UNION ALL

            SELECT
                projects.id,
                projects.title AS task_title,
                projects.deadline AS due_date,
                projects.status,
                projects.title AS project_title
            FROM projects
            WHERE projects.deadline >= CURRENT_DATE::text
              AND projects.status != 'completed'

            ORDER BY due_date ASC
        """).fetchall()
    finally:
        conn.close()

    return jsonify(deadlines)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
