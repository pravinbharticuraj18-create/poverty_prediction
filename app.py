from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("model/poverty_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    values = [
        float(request.form["POP_CHNG"]),
        float(request.form["N_EMPLD"]),
        float(request.form["TAX_RATE"]),
        float(request.form["PT_PHONE"]),
        float(request.form["PT_RURAL"]),
        float(request.form["AGE"])
    ]

    prediction = model.predict([values])[0]

    return render_template(
        "index.html",
        prediction_text=f"Predicted PT_POOR: {round(prediction,2)}"
    )

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
