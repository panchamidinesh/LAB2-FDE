# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 10:50:19 2025

@author: ADMIN
"""

# DA.py
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Load processed data
# -------------------------------
df = pd.read_csv("data_warehouse/processed_patient_data.csv")

# -------------------------------
# Analysis: Top 5 doctors by avg feedback score
# -------------------------------
doctor_feedback = (
    df.groupby(['doctor_id', 'doctor_name'])['patient_feedback_score']
    .mean()
    .sort_values(ascending=False)
    .head(5)
    .reset_index()
)

# Analysis: Top 5 doctors by patient count
doctor_patients = (
    df.groupby(['doctor_id', 'doctor_name'])['patient_id']
    .nunique()
    .sort_values(ascending=False)
    .head(5)
    .reset_index()
)

# -------------------------------
# Visualization
# -------------------------------
# Plot avg feedback
plt.figure(figsize=(8, 5))
plt.bar(doctor_feedback['doctor_name'], doctor_feedback['patient_feedback_score'], color='skyblue')
plt.title('Top 5 Doctors by Avg Feedback Score')
plt.xticks(rotation=45, ha='right')
plt.ylabel('Avg Feedback Score')
plt.tight_layout()
plt.show()

# Plot patient counts
plt.figure(figsize=(8, 5))
plt.bar(doctor_patients['doctor_name'], doctor_patients['patient_id'], color='orange')
plt.title('Top 5 Doctors by Patient Count')
plt.xticks(rotation=45, ha='right')
plt.ylabel('Number of Patients')
plt.tight_layout()
plt.show()

# -------------------------------
# Feedback to Data Engineer
# -------------------------------
print("\n--- Feedback to Data Engineer ---")
if df['patient_feedback_score'].isnull().sum() > 0:
    print("⚠ Some feedback scores are missing — may affect analysis.")
if df['review_date'].isnull().sum() > 0:
    print("⚠ Some review dates are missing or invalid.")

print("\n--- Summary ---")
print(doctor_feedback)
