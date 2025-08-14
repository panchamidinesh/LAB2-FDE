# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 10:49:37 2025

@author: ADMIN
"""

# ETL.py
import pandas as pd
import os

# -------------------------------
# Stage 1: Setup
# -------------------------------
os.makedirs("data_warehouse", exist_ok=True)

# -------------------------------
# Stage 2: Ingestion
# -------------------------------
patients_df = pd.read_csv("patients_data_with_doctor.csv")
doctors_df = pd.read_csv("doctors_info.csv")
feedback_df = pd.read_json("patient_feedback.json")

# -------------------------------
# Stage 3: Cleansing
# -------------------------------
# Standardize date formats
if 'admission_date' in patients_df.columns:
    patients_df['admission_date'] = pd.to_datetime(patients_df['admission_date'], errors='coerce')

feedback_df['review_date'] = pd.to_datetime(feedback_df['review_date'], errors='coerce')

# Fill missing doctor specialization
# Fill missing doctor specialization if column exists
if 'specialization' in doctors_df.columns:
    doctors_df['specialization'] = doctors_df['specialization'].fillna("General")
else:
    print("⚠ 'specialization' column not found in doctors_info.csv — skipping fillna.")

# -------------------------------
# Stage 4: Transformation
# -------------------------------
# Merge patients with doctor info
merged_df = pd.merge(patients_df, doctors_df, on='doctor_id', how='left')

# Merge with feedback
merged_df = pd.merge(merged_df, feedback_df, on=['patient_id', 'treatment_id'], how='left')

# Remove rows with missing patient_id or doctor_id
merged_df = merged_df.dropna(subset=['patient_id', 'doctor_id'])

# -------------------------------
# Stage 5: Load to Warehouse
# -------------------------------
processed_path = "data_warehouse/processed_patient_data.csv"
merged_df.to_csv(processed_path, index=False)

print(f"✅ ETL complete. Data saved to {processed_path}")
