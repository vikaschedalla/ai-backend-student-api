import joblib

model = joblib.load("model.pkl")

def predict_grade(hours: int):
    prediction = model.predict([[hours]])
    return round(float(prediction[0]), 2)