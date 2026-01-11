# app.py

import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Network Intrusion Detection")

st.title("🛡️ Network Intrusion Detection System")

# Load trained objects
lof = joblib.load("lof_model.pkl")
scaler = joblib.load("scaler.pkl")

uploaded_file = st.file_uploader(
    "Upload Network Traffic CSV",
    type=["csv"]
)

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # Encode categorical features
    df_encoded = pd.get_dummies(df)

    # Align columns with training data
    df_encoded = df_encoded.reindex(
        columns=scaler.feature_names_in_,
        fill_value=0
    )

    # Scale
    scaled_data = scaler.transform(df_encoded)

    # Predict intrusions
    lof_pred = lof.predict(scaled_data)

    # -1 = intrusion
    df["Intrusion_Detected"] = (lof_pred == -1)

    total_intrusions = df["Intrusion_Detected"].sum()

    st.subheader(f"🚨 Total Intrusions Detected: {total_intrusions}")
    st.dataframe(df[df["Intrusion_Detected"]])
