from flask import Flask, jsonify

app = Flask(__name__)
import json
from pathlib import Path
from flask import Flask, jsonify

app = Flask(__name__)

DATA_FILE = Path(__file__).parent / "data" / "projects.json"

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/projects")
def projects():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return jsonify(json.load(f))
