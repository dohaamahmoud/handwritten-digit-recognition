# Handwritten Digit Recognition

## Project Overview
This project is a Deep Learning application that recognizes handwritten digits (0–9) using a Convolutional Neural Network (CNN).

The user can draw a digit using a Flutter application, and the trained model predicts the digit through a Flask API.

## Dataset
- Dataset: MNIST
- Training images: 60,000
- Testing images: 10,000
- Image size: 28 × 28 pixels
- Color: Grayscale
- Classes: 10 digits (0–9)

## Model
A Convolutional Neural Network (CNN) was built using TensorFlow and Keras.

The model was trained to classify handwritten digits into 10 categories.

## Model Performance
The model achieved the following results:

- **Test Accuracy:** 99.01%
- **Test Loss:** 0.0277

## Technologies Used
- Python
- TensorFlow / Keras
- NumPy
- Flask
- Flask-CORS
- Pillow
- SciPy
- Flutter
- Dart

## Project Structure
```text
Handwritten_Digit_Recognition/
│
├── app.py
├── handwritten_digit_model.keras
├── requirements.txt
├── training_notebook.ipynb
├── processed_digit.png
└── test_digit2.png
```

## How It Works
1. The user draws a digit in the Flutter application.
2. The image is processed and resized to 28 × 28 pixels.
3. Flutter sends the image to the Flask API.
4. The trained CNN model predicts the digit.
5. The API returns the predicted digit and confidence score.
6. The Flutter application displays the result.

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Flask API:

```bash
python app.py
```

The API runs locally at:

```text
http://127.0.0.1:5000
```

## API Endpoint

- **GET /** — Checks whether the API is running.
- **POST /predict** — Receives a 28 × 28 digit image and returns the prediction and confidence.

## Author
**Dohaa Mahmoud**
