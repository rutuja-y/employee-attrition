from fastapi import FastAPI, UploadFile, File
import pandas as pd
import io

from backend.model_utils import train_model, test_model, predict_single
from backend.schemas import EmployeeData

app = FastAPI(title="Employee Attrition API")


@app.get("/")
def home():
    return {"message": "API running"}


@app.post("/train")
async def train(file: UploadFile = File(...)):
    content = await file.read()
    df = pd.read_csv(io.BytesIO(content))

    acc = train_model(df)

    return {
        "message": "Model trained",
        "accuracy": round(acc, 4)
    }


@app.post("/test")
async def test(file: UploadFile = File(...)):
    content = await file.read()
    df = pd.read_csv(io.BytesIO(content))

    acc = test_model(df)

    if acc is None:
        return {"error": "Train model first"}

    return {
        "message": "Model tested",
        "accuracy": round(acc, 4)
    }


@app.post("/predict")
def predict(data: EmployeeData):
    pred = predict_single(data.dict())

    if pred is None:
        return {"error": "Train model first"}

    return {"prediction": pred}
