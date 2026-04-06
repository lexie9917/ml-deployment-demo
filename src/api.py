from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="Numeric Classifier API")


clf = joblib.load("models/clf_logreg.joblib")
scaler = joblib.load("models/scaler.joblib")

class PredictIn(BaseModel):
    
    features: list[float]

@app.get("/health")
def health():
    return {"status": "RMD-OK"}

@app.post("/predict")
def predict(payload: PredictIn):
    feats = payload.features
    if len(feats) != 2:
        raise HTTPException(
            status_code=400,
            detail="Expected 2 features, got " + str(len(feats))
        )

    X = np.array(feats, dtype=float).reshape(1, -1)
    Xs = scaler.transform(X)
    pred = clf.predict(Xs)[0]

    resp = {"prediction": (pred.item() if hasattr(pred, "item") else 
pred)}
    if hasattr(clf, "predict_proba"):
        resp["probability"] = float(np.max(clf.predict_proba(Xs)))
    else:
        resp["probability"] = None
    return resp

