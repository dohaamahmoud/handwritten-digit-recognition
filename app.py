
from flask import Flask, request, jsonify
from flask_cors import CORS
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np

app = Flask(__name__)
CORS(app)

# Load the trained MNIST model
model = load_model("handwritten_digit_model.keras")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Handwritten Digit Recognition API is running!"
    })


@app.route("/predict", methods=["POST"])
def predict():

    if "image" not in request.files:
        return jsonify({
            "error": "No image uploaded"
        }), 400

    try:
        file = request.files["image"]

        # Read the image prepared by Flutter
        image = Image.open(file).convert("L")

        # Flutter already prepares a 28x28 image
        if image.size != (28, 28):
            return jsonify({
                "error": "Image must be 28x28 pixels"
            }), 400

        # Convert pixel values to 0..1
        img_array = np.array(image).astype("float32") / 255.0

        # Prepare input for the model
        img_array = img_array.reshape(1, 28, 28, 1)

        # Predict digit
        predictions = model.predict(img_array, verbose=0)

        predicted_digit = int(np.argmax(predictions))
        confidence = float(np.max(predictions))

        return jsonify({
            "prediction": predicted_digit,
            "confidence": confidence
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
