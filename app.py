from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Python CI Pipeline!"

@app.route("/hello")
def hello():
    return jsonify({
        "message": "Hello from Flask Application"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "Application is running"
    })

if __name__ == "__main__":
    app.run(debug=True)