from flask import Flask, jsonify
import os
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "PFE GitOps - Pipeline Automatisé",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "timestamp": str(datetime.datetime.now()),
        "status": "running"
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/metrics-info')
def metrics():
    return jsonify({"uptime": "ok", "service": "gitops-app"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)