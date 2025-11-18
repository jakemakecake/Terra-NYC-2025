# dummy_model.py
# Simple stand-in for a real ML model

def run_inference(image_array=None):
    # You can later route real image data in,
    # but for now we just return a fixed result.
    return {
        "label": "healthy",
        "confidence": 0.90
    }
import numpy as np

# Simulated model: always return "healthy" with 0.90 confidence
def run_inference(image_array):
    return {
        "label": "healthy",
        "confidence": 0.90
    }
