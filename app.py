from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model
model = pickle.load(open("model/model.pkl", "rb"))

# Load encoders
le_district = pickle.load(open("model/le_district.pkl", "rb"))
le_soil = pickle.load(open("model/le_soil.pkl", "rb"))
le_season = pickle.load(open("model/le_season.pkl", "rb"))
le_water = pickle.load(open("model/le_water.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    district = request.form["district"]
    soil = request.form["soil"]
    season = request.form["season"]
    water = request.form["water"]

    # Encode inputs
    district = le_district.transform([district])[0]
    soil = le_soil.transform([soil])[0]
    season = le_season.transform([season])[0]
    water = le_water.transform([water])[0]

    input_data = np.array([[district, soil, season, water]])

    prediction = model.predict(input_data)

    result = prediction[0]

    return render_template("result.html", crop=result)


if __name__ == "__main__":
    app.run(debug=True)