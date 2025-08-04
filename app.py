from flask import Flask, render_template, jsonify
import json
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/latest")
def latest():
    if os.path.exists("static/latest_signal.json"):
        with open("static/latest_signal.json") as f:
            return jsonify(json.load(f))
    return jsonify({"message": "No signal yet"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
