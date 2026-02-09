from flask import Flask, request, jsonify
from ai_engine import generate_outfit

app = Flask(__name__)

@app.route("/")
def home():
    return "StyleSense Backend Running"

@app.route("/generate-outfit", methods=["POST"])
def generate():
    data = request.json
    return jsonify(generate_outfit(data))

if __name__ == "__main__":
    app.run(debug=True)
