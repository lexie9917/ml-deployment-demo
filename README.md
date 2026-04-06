## Overview

This project demonstrates a simple end-to-end machine learning deployment pipeline, including model serving, user interaction, and reproducible execution.

A trained classifier is exposed via a FastAPI service and connected to a lightweight Streamlit interface for interactive predictions. The project emphasizes reproducibility, basic validation, and structured workflows for reliable usage.

> 
> For Docker builds, use deployment/Dockerfile.api. Additional Dockerfiles are kept for reference and comparison.
>
> This project focuses on making ML models usable and reliable beyond experimentation.
>
> ## Key Features

- API-based model serving with FastAPI (`/health`, `/predict`)
- Interactive frontend using Streamlit
- Reproducible setup via Docker and local environments
- Basic validation checks for model inputs and endpoints
- Modular project structure with test support

## 1) Snapshot -- What I have in this repo

- **API (Week 6 focus)**: week5-week6/src/api.py ->  FastAPI with /health and /predict that loads the saved scaler + classifier.
- **UI (Week 6 focus)**: week5-week6/src/app.py  -> Simple Streamlit form that calls POST /predict and shows the result.
- **Primary Dockerfile**:  deployment/Dockerfile.api  -> Builds a minimal image for the API.
- **Legacy Dockerfiles (evidence only)**: deployment/legacy/ e.g., Dockerfile.root.demo, Dockerfile.week4.
- **Reports**: weekly reports of previous practices
- **Other course work**: week4/, src/, test/ -> keep earlier practice

## 2) How to try
> Any one option below is fine. Each block shows a copy-paste path to a working demo and expected output.

### Option A: run locally (venv)
- **Step 1: start the API**
```bash
cd week5-week6
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# run API
uvicorn src.api:app --host 0.0.0.0 --port 8000 --log-level debug
```

- **Step 2: quick check in a new terminal**
```bash
# quick checks
curl http://localhost:8000/health
# expected: {"status":"RMD-OK"}

curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"features":[0.1, 1.0]}'
# expected: {"prediction":0,"probability":0.99...}
```

### Option B: build & run with Docker
```bash
# from repo root
docker build -f deployment/Dockerfile.api -t myapi .
docker run --rm -p 8000:8000 myapi

# in another terminal
curl http://localhost:8000/health
# expected: {"status":"RMD-OK"}
```

### Option C: lauch the Streamlit client (while API is running)
```bash
# terminal 1: keep API running (from Option A or B)

# terminal 2: start UI
cd week5-week6
streamlit run src/app.py
# open the browser, keep the default API URL http://localhost:8000/predict
# enter "0.1, 1.0" in the text box → click Predict
# expected: "Prediction: 0" with a high probability
```

## 3) Why these pieces matter (reproducibility in general)
- **Clear entry**: one primary Dockerfile (deployment/Dockerfile.api) avoids the “which Dockerfile?” problem.
- **Environment capture**: requirements.txt in week5-week6/ locks the exact deps needed by the API + UI.
- **Deterministic loading**: models (scaler.joblib, clf_logreg.joblib) are loaded in api.py once at startup; same artifacts → same outputs.
- **Minimal checks**: /health and a tiny curl to /predict make it obvious the service is alive and returning something sensible.
- **Multiple run paths**: venv, Docker, and Streamlit client.

## 4) Samll deep-dives: model interface ((`n_features_in_`))
- **What I checked**: My Week 5-6 pipeline was trained with exactly 2 numeric features. To make sure the API matches the model contract, I load the saved model and print n_features_in_. If both say 2, the input schema {"features": [float, float]}is correct. If it’s not 2, something’s out of sync (preprocessing or model file), and /predict will likely throw a shape/feature-name error. This is a reproducible sanity check before running the demo.
- **Code**: Sanity check — model expects 2 numeric features

```bash
python - <<'PY'
import joblib

clf = joblib.load("week5-week6/models/clf_logreg.joblib")  
scaler = joblib.load("week5-week6/models/scaler.joblib")

print("clf.n_features_in_    =", getattr(clf, "n_features_in_", "N/A"))
print("scaler.n_features_in_ =", getattr(scaler, "n_features_in_", "N/A"))
PY
# expected:
# clf.n_features_in_    = 2
# scaler.n_features_in_ = 2
```

## 5) Improvements

- Simplified Docker setup by consolidating multiple Dockerfiles into a single primary configuration.
- Improved output clarity by aligning commands with expected results for easier verification.
- Focused on macOS-based setup to ensure consistency with the development environment.

  
## 6) Debugging & Iteration

During development, I encountered issues related to API connectivity and service orchestration.

- Resolved API connection errors by verifying server status, port configuration, and execution environment. Ensured endpoints (`/health`, `/predict`) responded correctly before integrating with the frontend.

- Identified and fixed integration issues between the API and Streamlit interface by validating request order and ensuring correct port mapping in Docker.

These iterations helped improve the reliability of the system and clarified the importance of validating each component independently before integration.


## 7) Next steps
- Package the model artifact better (e.g., versioned models/ with a simple loader), and pin a requirements.lock (pip-tools or Poetry) for exact builds.
- Makefile targets for run-api, run-ui, test, and docker-build so the commands are discoverable.
- Basic tests for /health and /predict (even one smoke test) to catch breaking changes.
