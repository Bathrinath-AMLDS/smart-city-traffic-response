
from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

model = joblib.load(
    "random_forest_model.pkl"
)

@app.route("/predict", methods=["POST"])

def predict():

    data = request.get_json()

    features = [[
        data["Hour"],
        data["DayOfWeek"],
        data["IsWeekend"],
        data["Hour_Sin"],
        data["Hour_Cos"],
        data["temp_scaled"],
        data["clouds_all"],
        data["HasPrecipitation"]
    ]]

    prediction = model.predict(features)[0]

    return jsonify(
        {
            "PredictedTrafficVolume":
            float(prediction)
        }
    )

if __name__ == "__main__":
    app.run(debug=True)
