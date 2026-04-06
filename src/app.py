import streamlit as st
import requests

st.title("Numeric Classifier (Week 6)")

st.write("Enter 2 numeric features in the same order as training. Example: 0.1, 1.0")
raw = st.text_input("Features", value="0.1, 1.0")

api_url = st.text_input("API URL", value="http://localhost:8000/predict")

def parse_features(s: str):
    try:
        vals = [float(x.strip()) for x in s.split(",") if x.strip() != ""]
        return vals
    except Exception:
        return None

if st.button("Predict"):
    feats = parse_features(raw)
    if feats is None:
        st.error("Failed to parse input. Please enter comma-separated numbers, e.g. 0.1, 1.0")
    elif len(feats) != 2:
        st.error("Exactly 2 features required, got " + str(len(feats)))
    else:
        try:
            r = requests.post(api_url, json={"features": feats}, timeout=10)
            if r.ok:
                out = r.json()
                st.success("Prediction: " + str(out.get("prediction")))
                st.write("Probability: " + str(out.get("probability")))
            else:
                st.error("API error " + str(r.status_code) + ": " + r.text)
        except Exception as e:
            st.error("Request failed: " + str(e))

