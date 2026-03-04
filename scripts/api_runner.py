from flask import Flask, jsonify
import subprocess
import os

app = Flask(__name__)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

@app.route("/run-batch", methods=["POST"])
def run_batch():
    try:
        result = subprocess.run(
            ["python", os.path.join(PROJECT_ROOT, "scripts", "run_batch.py")],
            capture_output=True,
            text=True
        )

        return jsonify({
            "status": "success",
            "stdout": result.stdout,
            "stderr": result.stderr
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


if __name__ == "__main__":
    app.run(port=5001)