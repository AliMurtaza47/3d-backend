from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "API running"

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    prompt = data.get("prompt")

    return jsonify({
        "status": "ok",
        "prompt": prompt,
        "message": "Backend working (no AI yet)"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
