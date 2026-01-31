import numpy as np
import pandas as pd

np.random.seed(42)

N_SAMPLES = 1000

data = []

for _ in range(N_SAMPLES):
    age = np.random.randint(18, 60)
    sex = np.random.choice([0, 1])
    height_cm = np.random.normal(172, 8)
    weight_kg = np.random.normal(75, 12)
    body_fat_pct = np.clip(np.random.normal(18, 6), 8, 35)
    experience_level = np.random.choice([0, 1, 2], p=[0.4, 0.4, 0.2])

    training_days = np.random.randint(2, 6)
    weekly_sets = np.random.randint(6, 30)
    avg_intensity = np.random.uniform(6.0, 9.5)
    sleep_hours = np.random.uniform(5.5, 8.5)
    protein = np.random.uniform(1.2, 2.4)
    caloric_surplus = np.random.randint(-200, 600)
    consistency_weeks = np.random.randint(1, 24)

    # ---- Regla de ganancia muscular ----
    base_gain = (
        0.25
        + 0.03 * training_days
        + 0.01 * weekly_sets
        + 0.05 * (protein - 1.2)
        + 0.04 * (sleep_hours - 6)
    )

    experience_factor = {0: 1.3, 1: 1.0, 2: 0.7}[experience_level]
    caloric_factor = 1.1 if caloric_surplus > 200 else 0.9 if caloric_surplus < 0 else 1.0

    muscle_gain = base_gain * experience_factor * caloric_factor
    muscle_gain = np.clip(muscle_gain, 0.05, 1.2)

    # ---- Riesgo de estancamiento ----
    plateau_risk = 0.6
    plateau_risk -= 0.05 * training_days
    plateau_risk -= 0.03 * protein
    plateau_risk -= 0.04 * sleep_hours
    plateau_risk += 0.15 if experience_level == 2 else 0
    plateau_risk += 0.1 if weekly_sets < 10 else 0
    plateau_risk = np.clip(plateau_risk, 0.05, 0.95)

    data.append([
        age, sex, height_cm, weight_kg, body_fat_pct, experience_level,
        training_days, weekly_sets, avg_intensity, sleep_hours,
        protein, caloric_surplus, consistency_weeks,
        muscle_gain, plateau_risk
    ])

columns = [
    "age", "sex", "height_cm", "weight_kg", "body_fat_pct", "experience_level",
    "training_days", "weekly_sets", "avg_intensity", "sleep_hours",
    "protein", "caloric_surplus", "consistency_weeks",
    "muscle_gain_kg_month", "plateau_risk"
]

df = pd.DataFrame(data, columns=columns)
df.to_csv("data/synthetic_training_data.csv", index=False)

print("Dataset generado:", df.shape)
print(df.columns.tolist())
