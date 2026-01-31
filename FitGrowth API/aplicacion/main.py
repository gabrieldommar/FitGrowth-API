from fastapi import FastAPI
from routers import users, habits, predictions

app = FastAPI(
    title="Muscle Gain Prediction API",
    description="API para predecir ganancia muscular mensual basada en datos de usuario y hábitos de entrenamiento.",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(habits.router)
app.include_router(predictions.router)

@app.get("/")
async def rutas():
    return {
        "message": "Bienvenido a la API de predicción de ganancia muscular",
        "rutas_disponibles": [
            "/users",
            "/habits",
            "/predictions"
        ]
    }