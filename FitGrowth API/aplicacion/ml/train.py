import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import root_mean_squared_error, r2_score

# 1. Cargar dataset
df = pd.read_csv("C:\\Users\\User\\Documents\\proyectos\\data\\synthetic_training_data.csv")

# 2. Features y target
FEATURES = [
    "age",
    "sex",
    "height_cm",
    "weight_kg",
    "body_fat_pct",
    "experience_level",
    "training_days",
    "weekly_sets",
    "avg_intensity",
    "sleep_hours",
    "protein",
    "caloric_surplus",
    "consistency_weeks"
]

TARGET = "muscle_gain_kg_month"

X = df[FEATURES]
y = df[TARGET]


# 3. Train / test split
x_train, x_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Modelo
model = RandomForestRegressor(
    n_estimators=200,
    max_depth=10,
    random_state=42
)

# 5. Entrenamiento
model.fit(x_train, y_train)

# 6. Evaluación
y_pred = model.predict(x_test)
rmse = root_mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)


print(f"Muscle Gain Prediction Model Evaluation: {y_pred.shape[0]} samples")
print(f"RMSE: {rmse:.3f}")
print(f"R2: {r2:.3f}")

# 7. Guardar modelo
joblib.dump(model, "C:\\Users\\User\\Documents\\proyectos\\aplicacion\\ml\\muscle_gain_model.pkl")
print("Modelo guardado correctamente")
