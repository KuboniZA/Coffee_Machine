from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) #This is NB for dev

@app.route("/api/hello", methods=["GET", "POST"])
def hello():
    return jsonify({"message": "Hello from Flask"})

if __name__ == "__main__":
    app.run(debug=True)