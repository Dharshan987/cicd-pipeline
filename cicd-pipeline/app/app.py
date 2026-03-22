from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "CI/CD Pipeline Demo App",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/api/info")
def info():
    return jsonify({
        "app": "cicd-demo",
        "environment": os.getenv("ENVIRONMENT", "development"),
        "author": "Dharshan R"
    })

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
