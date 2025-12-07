from flask import Flask, render_template, request
import joblib
import numpy as np
import os

app = Flask(__name__)

# Load the model from the Docker container directory
model_path = os.path.join(os.getcwd(), "solar_rf_small.pkl")
model = joblib.load(model_path)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    IRRADIATION = float(request.form["IRRADIATION"])
    DC_lag_1 = float(request.form["DC_lag_1"])
    DC_lag_24 = float(request.form["DC_lag_24"])
    DC_roll_3 = float(request.form["DC_roll_3"])
    MODULE_TEMPERATURE = float(request.form["MODULE_TEMPERATURE"])

    features = np.array([[IRRADIATION, DC_lag_1, DC_lag_24, DC_roll_3, MODULE_TEMPERATURE]])
    prediction = model.predict(features)[0]

    return render_template("index.html", prediction_value=round(prediction, 2))

if __name__ == "__main__":
    app.run(debug=True)
