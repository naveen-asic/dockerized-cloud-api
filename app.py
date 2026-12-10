from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)
DB = os.getenv("DB_PATH", "incidents.db")


def connect():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS incidents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                severity TEXT NOT NULL,
                status TEXT DEFAULT 'Open',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)


@app.route("/health", methods=["GET"])
def health():
    with connect() as conn:
        conn.execute("SELECT 1")
    return jsonify(status="healthy", database="connected")


@app.route("/incidents", methods=["POST"])
def create_incident():
    data = request.get_json(silent=True) or {}
    title = data.get("title")
    severity = data.get("severity")

    if not isinstance(title, str) or not title.strip():
        return jsonify(error="Title is required"), 400

    if severity not in ["Low", "Medium", "High", "Critical"]:
        return jsonify(error="Invalid severity"), 400

    with connect() as conn:
        cursor = conn.execute(
            "INSERT INTO incidents (title, severity) VALUES (?, ?)",
            (title, severity)
        )
        incident_id = cursor.lastrowid

    return jsonify(message="Incident created",
                   id=incident_id), 201


@app.route("/incidents", methods=["GET"])
def get_incidents():
    with connect() as conn:
        rows = conn.execute(
            "SELECT * FROM incidents ORDER BY id"
        ).fetchall()
    return jsonify([dict(row) for row in rows])


@app.route("/incidents/<int:id>", methods=["PUT"])
def update_incident(id):
    data = request.get_json(silent=True) or {}
    status = data.get("status")

    if status not in ["Open", "In Progress", "Resolved"]:
        return jsonify(error="Invalid status"), 400

    with connect() as conn:
        cursor = conn.execute(
            "UPDATE incidents SET status=? WHERE id=?",
            (status, id)
        )
        if cursor.rowcount == 0:
            return jsonify(error="Incident not found"), 404

    return jsonify(message="Incident updated")


@app.route("/incidents/<int:id>", methods=["DELETE"])
def delete_incident(id):
    with connect() as conn:
        cursor = conn.execute(
            "DELETE FROM incidents WHERE id=?", (id,)
        )
        if cursor.rowcount == 0:
            return jsonify(error="Incident not found"), 404

    return jsonify(message="Incident deleted")


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
