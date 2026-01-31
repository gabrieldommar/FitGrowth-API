from fastapi import APIRouter
from pydantic import BaseModel
from  .users import users_list
from .habits import habits_list
import pandas as pd
import joblib

#instancializacion de modelos entrenados
model_1 = joblib.load("C:\\Users\\User\\Documents\\proyectos\\aplicacion\\ml\\muscle_gain_model.pkl")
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

router = APIRouter(prefix="/predictions", tags=["predictions"])

class PredictionRequest(BaseModel):
    muscle_gain_kg_month : float
    plateau_risk : float
    adherence_score : float
    recomendation : str

predictions_list = [{"muscle_gain_kg_month": 0.5, "plateu_risk": 0.2, "adherence_score": 85.0, "recomendation": "Increase protein intake"}]


usuario_data = {**users_list[-1], **habits_list[-1]}  # Combinacion del ultimo usuario y sus habitos
usuario_data = {feature: usuario_data.get(feature, 0) for feature in FEATURES} # Asegurar el orden de las columnas

def muscle_gain_prediction(data):
    data = pd.DataFrame([data]) # Convertir a DataFrame para predicción
    return model_1.predict(data)[0]


def calculate_adherence(habits):
    score = 0
    if habits["training_days"] >= 3:
        score += 20
    if habits["weekly_sets"] >= 10:
        score += 20
    if habits["sleep_hours"] >= 7:
        score += 20
    if habits["protein"] >= 1.6:
        score += 20
    if habits["consistency_weeks"] >= 4:
        score += 20

    return min(score, 100)

def generate_recommendation(habits):
    if habits["sleep_hours"] < 6:
        return "Dormís poco. Mejorar el sueño tendría un gran impacto en la hipertrofia."
    if habits["protein"] < 1.4:
        return "La ingesta de proteína es baja para ganar masa muscular."
    if habits["weekly_sets"] < 10:
        return "El volumen semanal es bajo. Considerá aumentarlo progresivamente."
    if habits["training_days"] < 3:
        return "Entrenar más días por semana puede mejorar los resultados."
    return "Buen plan general. Mantené la consistencia y progresión."

@router.post("/", response_model=PredictionRequest)
async def create_prediction(data: dict = usuario_data, habits: dict = habits_list[-1]):
    muscle_gain = muscle_gain_prediction(data)
    adherence_score = calculate_adherence(habits)
    plateau_risk = round(max(0.05, 1 - (adherence_score / 100)), 2)
    recomendation = generate_recommendation(habits)
    prediction = PredictionRequest(
        muscle_gain_kg_month=muscle_gain,
        plateau_risk=plateau_risk,
        adherence_score=adherence_score,
        recomendation=recomendation
    )

    predictions_list.append(prediction)
    return prediction
