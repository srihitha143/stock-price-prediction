from flask import Flask, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

# load model
model = pickle.load(open("stock_model.pkl", "rb"))

@app.route("/")
def home():
    return "Stock Prediction API Running"

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    close = data["Close"]
    ma20 = data["MA_20"]
    ma50 = data["MA_50"]
    volatility = data["Volatility_20"]
    price_range = data["Price Range"]

    features = np.array([[close, ma20, ma50, volatility, price_range]])

    prediction = model.predict(features)

    return jsonify({
        "Predicted Next Day Price": float(prediction[0])
    })


if __name__ == "__main__":
    app.run(debug=True)