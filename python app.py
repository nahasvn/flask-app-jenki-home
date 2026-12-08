from flask import Flask, jsonify, request

# Initialize the Flask application
app = Flask(__name__)

# Basic HTML route
@app.route("/")
def home():
    return "<h1>Hello, World!</h1>"

# Dynamic route with URL parameter
@app.route("/user/<name>")
def greet_user(name):
    return f"<p>Welcome, {name}!</p>"

# Simple JSON API route (GET and POST)
@app.route("/api/data", methods=["GET", "POST"])
def handle_data():
    if request.method == "POST":
        payload = request.get_json()
        return jsonify({"received": payload}), 201
    return jsonify({"status": "running", "message": "Send a POST request with JSON"})

if __name__ == "__main__":
    # Run the development server with auto-reload enabled
    app.run(debug=True)
