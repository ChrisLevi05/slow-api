from flask import Flask, jsonify
import time
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return "slow-api is running"

@app.route("/api/time")
def get_time():
    time.sleep(1)  # simule un traitement lent d'une seconde
    return jsonify({"time": datetime.datetime.utcnow().isoformat() + "Z"})
