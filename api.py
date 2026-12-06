from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

app = FastAPI()

model = pickle.load(
    open("fraud_detection_model.pkl", "rb")
)

class CustomerData(BaseModel):
    features: list

@app.get("/")
def home():
    return {"message": "Credit Risk API Running"}

@app.post("/predict")
def predict(data: CustomerData):

    features = np.array(data.features).reshape(1, -1)

    prediction = model.predict(features)[0]

    return {
        "prediction": int(prediction)
    }