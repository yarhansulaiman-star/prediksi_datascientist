from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()
model = joblib.load("model.pkl")

class RumahInput(BaseModel):
    bedrooms: int
    bathrooms: int
    sqft_living: float
    sqft_lot: float
    floors: int
    waterfront: int
    view: int
    condition: int
    grade: int
    sqft_above: float
    sqft_basement: float
    yr_built: int
    yr_renovated: int
    zipcode: int
    lat: float
    long: float
    sqft_living15: float
    sqft_lot15: float

@app.post("/predict")
def predict(data: RumahInput):
    features = [[
        data.bedrooms, data.bathrooms, data.sqft_living, data.sqft_lot,
        data.floors, data.waterfront, data.view, data.condition, data.grade,
        data.sqft_above, data.sqft_basement, data.yr_built, data.yr_renovated,
        data.zipcode, data.lat, data.long, data.sqft_living15, data.sqft_lot15
    ]]
    price = model.predict(features)
    return {"harga_prediksi": f"${price[0]:,.2f}"}