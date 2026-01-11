
## train_model.py

import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import DBSCAN
from sklearn.neighbors import LocalOutlierFactor

## local dataset

df = pd.read_csv("data/network.csv")

## one hot encode categorical columns

df_encoded = pd.get_dummies(df)

## feature scaling

scaler = StandardScaler()
scaled_data = scaler.fit_transform(df_encoded)

## DBSCAN (offline analysis only)

dbscan = DBSCAN(
    eps=2.5,
    min_samples=10,
    n_jobs=-1
)

dbscan_labels = dbscan.fit_predict(scaled_data)

## -1 means intrusion

df["dbscan_anomaly"] = (dbscan_labels == -1).astype(int)

## LOF (novelty mode)

lof = LocalOutlierFactor(
    n_neighbors=20,
    contamination=0.02,
    novelty=True
)

## fit only (no predict here)

lof.fit(scaled_data)

## save models and scaler

joblib.dump(lof,"lof_model.pkl")
joblib.dump(scaler,"scaler.pkl")

print("LOF trained with novelty=True and saved successfully")

