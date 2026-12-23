from flask import Flask, request
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier

app = Flask(__name__)

iris = load_iris()
model = DecisionTreeClassifier(random_state=42)
model.fit(iris.data, iris.target)


@app.get("/")
def home():
    return {"message": "My Flask app is running"}
@app.post("/predict")
def predict():
    data = request.get_json(silent=True) or {}
    measurements = data.get("measurements") if isinstance(data, dict) else None

    if (
        not isinstance(measurements, list)
        or len(measurements) != 4
        or any(type(value) not in (int, float) or not 0 < value <= 100
               for value in measurements)):
        return {"error": "Enter four flower measurements in centimetres."}, 400

    flower_number = model.predict([measurements])[0]
       return {"prediction": str(iris.target_names[flower_number]), "version": "1.1"}