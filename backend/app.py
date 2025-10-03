import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime
from db import SessionAuth, SessionData  # engines chosen inside db.py

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": os.getenv("CORS_ORIGINS", "*").split(",")}})

@app.get("/api/health")
def health():
    return jsonify(status="ok", time=datetime.utcnow().isoformat()+"Z")

# --- EJEMPLOS de endpoints (reemplaza con los tuyos) ---
@app.get("/api/sample")
def sample():
    return jsonify(message="ShopTracker API lista (plantilla GCP Opción B).")

@app.post("/api/echo")
def echo():
    return jsonify(received=request.json or {})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 8080)))
