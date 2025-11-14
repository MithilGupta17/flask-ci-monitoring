from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/status", methods=["GET"])
def status():
    return jsonify({"status": "ok"})

@app.route("/sum", methods=["GET"])
def sum_api():
    a = request.args.get("a", None)
    b = request.args.get("b", None)
    try:
        if a is None or b is None:
            return jsonify({"error": "missing parameters a or b"}), 400
        a = float(a)
        b = float(b)
        return jsonify({"result": a + b})
    except ValueError:
        return jsonify({"error": "invalid numeric values"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
