from flask import Flask, request, jsonify
from argument_analyzer import analyze_argument

app = Flask(__name__)


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
    return response


@app.route("/analyze", methods=["POST", "OPTIONS"])
def analyze():
    if request.method == "OPTIONS":
        return ("", 204)
    data = request.get_json(silent=True) or {}
    argument = data.get("argument", "")
    result = analyze_argument(argument)
    return jsonify(result)


@app.get("/")
def root():
    return "Argument Strength Checker API running"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
