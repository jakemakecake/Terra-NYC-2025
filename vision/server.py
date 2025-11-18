from flask import Flask, request, jsonify
import numpy as np
from dummy_model import run_inference
from datetime import datetime
import os

app = Flask(__name__)

# Create logs directory if it doesn't exist
os.makedirs("../logs", exist_ok=True)

@app.route("/infer", methods=["POST"])
def infer():
    # In final version: get image from request
    # For now: use dummy array
    fake_image = np.zeros((224, 224, 3))  # placeholder

    result = run_inference(fake_image)

    # Write to log
    log_entry = f"{datetime.now()}, {result['label']}, {result['confidence']}\n"
    with open("../logs/inference_log.csv", "a") as f:
        f.write(log_entry)

    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

from flask import Flask, jsonify
from dummy_model import run_inference
from datetime import datetime
import os

app = Flask(__name__)

# Make sure logs directory exists
LOG_DIR = os.path.join(os.path.dirname(__file__), "..", "logs")
os.makedirs(LOG_DIR, exist_ok=True)
LOG_PATH = os.path.join(LOG_DIR, "inference_log.csv")

@app.route("/infer", methods=["POST"])
def infer():
    # In the future: read an image from the request
    # For now: just call the dummy model
    result = run_inference()

    # Log timestamp, label, confidence
    log_entry = f"{datetime.now()}, {result['label']}, {result['confidence']}\n"
    with open(LOG_PATH, "a") as f:
        f.write(log_entry)

    return jsonify(result)

if __name__ == "__main__":
    # Accessible from other devices on the same Wi-Fi
    app.run(host="0.0.0.0", port=5000)
