
## Project Overview

This project implements an unsupervised Network Intrusion Detection System (NIDS) using DBSCAN and Local Outlier Factor (LOF) with novelty detection.
The system learns patterns of normal network traffic and detects suspicious or malicious activity in unseen data.

A Streamlit dashboard is included to upload network traffic data and instantly identify intrusions.

## Problem Statement

Modern networks generate huge volumes of traffic.
Manually identifying intrusions is impossible.

👉 Goal: Automatically detect abnormal network behavior without labeled attack data.

## Algorithm Used

DBSCAN (Density-Based Clustering)

Detects global anomalies

Flags points in low-density regions

Automatically identifies noise (-1 label)

🔹 Local Outlier Factor (LOF) – Novelty Detection

Detects local anomalies

Compares each point with its nearest neighbors

Uses novelty=True to detect new unseen attacks

## Project is live on

https://network-intrusion-detection-gkhipqqzbmjyl44qkwabkg.streamlit.app/