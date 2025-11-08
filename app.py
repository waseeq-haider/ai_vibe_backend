# app.py

from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import os
from datetime import datetime
import uuid

app = Flask(__name__)

# Allow your local and deployed frontend origins
ALLOWED_ORIGINS = [
    "http://localhost:5173",     # local dev (Vite or similar)
    "http://127.0.0.1:5500",     # local HTML testing
    "https://ai-vibe-frontend.pages.dev",  # <-- replace with your Cloudflare Pages domain
]
CORS(app, resources={r"/*": {"origins": ALLOWED_ORIGINS}})

# Store CSV safely in your PythonAnywhere user directory
CSV_PATH = os.path.expanduser("~/data/submissions.csv")
os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"ok": True, "status": "Backend running fine"}), 200

@app.route("/api/submit", methods=["POST"])
def submit():
    data = request.get_json(silent=True) or {}

    # Basic validation
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    age_raw = data.get("age")

    if not name or not email:
        return jsonify({"ok": False, "error": "Name and email are required"}), 400

    try:
        age = int(age_raw) if age_raw not in (None, "", "null") else None
    except Exception:
        return jsonify({"ok": False, "error": "Invalid age"}), 400

    record = {
        "id": str(uuid.uuid4()),
        "name": name,
        "age": age,
        "email": email,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "ip": request.headers.get("X-Forwarded-For", request.remote_addr),
    }

    # Append to CSV
    df = pd.DataFrame([record])
    file_exists = os.path.exists(CSV_PATH)
    df.to_csv(CSV_PATH, mode="a", header=not file_exists, index=False)

    return jsonify({
        "ok": True,
        "message": "Form data saved successfully!",
        "id": record["id"]
    }), 200


if __name__ == "__main__":
    app.run(debug=True)
