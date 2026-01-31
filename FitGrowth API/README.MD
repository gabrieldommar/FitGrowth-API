# 🏋️ FitGrowth API

API REST para predecir ganancia muscular mensual basada en características personales del usuario y hábitos de entrenamiento, utilizando Machine Learning.

## 📋 Descripción

**FitGrowth API** es una aplicación desarrollada con FastAPI que permite:
- Gestionar perfiles de usuarios con datos antropométricos
- Registrar hábitos de entrenamiento semanales
- Predecir ganancia muscular mensual mediante un modelo Random Forest
- Calcular riesgo de estancamiento
- Obtener recomendaciones personalizadas basadas en análisis de adherencia

## 🚀 Características principales

- **Predicción ML**: Modelo Random Forest entrenado con 1000 muestras sintéticas
- **Validación de datos**: Schemas Pydantic con validación automática
- **API RESTful**: Endpoints organizados por recursos (users, habits, predictions)
- **Análisis exploratorio**: Notebook Jupyter con visualizaciones de correlaciones
- **Recomendaciones inteligentes**: Sistema de scoring de adherencia y sugerencias personalizadas

## 🛠️ Tecnologías utilizadas

- **Framework**: FastAPI 0.115.5
- **ML**: scikit-learn 1.5.2, Random Forest Regressor
- **Análisis de datos**: pandas, numpy, matplotlib, seaborn
- **Validación**: Pydantic 2.10.3
- **Persistencia**: joblib (modelos), CSV (datasets)

## 📁 Estructura del proyecto

```
fitgrowth-api/
│
├── app/
│   ├── main.py                 # Aplicación principal FastAPI
│   ├── routers/
│   │   ├── users.py           # Endpoints de usuarios
│   │   ├── habits.py          # Endpoints de hábitos
│   │   └── predictions.py     # Endpoints de predicciones
│   └── ml/
│       ├── train.py           # Script de entrenamiento del modelo
│       ├── generate_dataset.py # Generación de datos sintéticos
│       └── muscle_gain_model.pkl # Modelo entrenado
│
├── notebooks/
│   └── eda_training.ipynb     # Análisis exploratorio de datos
│
├── data/
│   └── synthetic_training_data.csv # Dataset de entrenamiento
│
├── requirements.txt           # Dependencias del proyecto
└── README.md                  # Documentación
```

## 📦 Instalación

### Prerrequisitos
- Python 3.11+
- pip

### Pasos

1. **Clonar el repositorio**
```bash
git clone <tu-repositorio>
cd fitgrowth-api
```

2. **Crear entorno virtual (recomendado)**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

## 🎯 Uso

### 1. Generar dataset sintético (opcional)
```bash
python app/ml/generate_dataset.py
```
Esto creará `data/synthetic_training_data.csv` con 1000 muestras.

### 2. Entrenar el modelo (opcional)
```bash
python app/ml/train.py
```
Genera `app/ml/muscle_gain_model.pkl` y muestra métricas:
- RMSE (Root Mean Squared Error)
- R² Score

### 3. Ejecutar la API
```bash
uvicorn app.main:app --reload
```

La API estará disponible en: `http://localhost:8000`

### 4. Documentación interactiva
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔌 Endpoints

### Root
- `GET /` - Mensaje de bienvenida y rutas disponibles

### Users (`/users`)
- `POST /users` - Crear nuevo usuario

**Request body:**
```json
{
  "age": 25,
  "sex": 0,
  "height_cm": 175.0,
  "weight_kg": 80.4,
  "body_fat_pct": 15.0,
  "experience_level": 1
}
```

**Campos:**
- `age`: 15-80 años
- `sex`: 0 (mujer) / 1 (hombre)
- `height_cm`: 140-210 cm
- `weight_kg`: 40-200 kg
- `body_fat_pct`: 5-50% (opcional)
- `experience_level`: 0 (novato) / 1 (intermedio) / 2 (avanzado)

### Habits (`/habits`)
- `POST /habits` - Registrar hábitos semanales

**Request body:**
```json
{
  "training_days": 4,
  "weekly_sets": 20,
  "avg_intensity": 7.5,
  "sleep_hours": 7.0,
  "protein": 1.6,
  "caloric_surplus": 200,
  "consistency_weeks": 12
}
```

**Campos:**
- `training_days`: 1-7 días/semana
- `weekly_sets`: 5-40 series totales
- `avg_intensity`: 5.0-10.0 (RPE)
- `sleep_hours`: 4.0-10.0 horas
- `protein`: 0.8-3.0 g/kg peso corporal
- `caloric_surplus`: -500 a +800 kcal
- `consistency_weeks`: 1-52 semanas

### Predictions (`/predictions`)
- `POST /predictions` - Generar predicción

**Response:**
```json
{
  "muscle_gain_kg_month": 0.45,
  "plateau_risk": 0.15,
  "adherence_score": 85.0,
  "recomendation": "Buen plan general. Mantené la consistencia y progresión."
}
```

## 🧠 Modelo de Machine Learning

### Características (Features)
El modelo utiliza 13 variables:
- **Personales**: edad, sexo, altura, peso, % grasa corporal, nivel de experiencia
- **Entrenamiento**: días/semana, series semanales, intensidad promedio, horas de sueño
- **Nutrición**: proteína (g/kg), superávit calórico
- **Adherencia**: semanas de consistencia

### Target
- `muscle_gain_kg_month`: Ganancia muscular en kg/mes

### Algoritmo
- **Random Forest Regressor**
- 200 estimadores
- Profundidad máxima: 10
- Train/Test split: 80/20

### Métricas esperadas
- **RMSE**: ~0.10-0.15 kg
- **R²**: ~0.75-0.85

## 📊 Análisis exploratorio

Ejecutar el notebook `notebooks/eda_training.ipynb` para visualizar:
- Distribución de ganancia muscular
- Matriz de correlaciones
- Variables más influyentes
- Relación volumen-ganancia
- Impacto del sueño y la experiencia

## 🎓 Sistema de recomendaciones

La API genera sugerencias personalizadas basándose en:

| Condición | Recomendación |
|-----------|---------------|
| Sueño < 6h | "Dormís poco. Mejorar el sueño tendría gran impacto en hipertrofia" |
| Proteína < 1.4 g/kg | "La ingesta de proteína es baja para ganar masa muscular" |
| Series < 10/semana | "El volumen semanal es bajo. Considerá aumentarlo progresivamente" |
| Días < 3/semana | "Entrenar más días puede mejorar los resultados" |
| Adherencia alta | "Buen plan general. Mantené la consistencia y progresión" |

### Scoring de adherencia (0-100)
- 20 pts: ≥3 días de entrenamiento
- 20 pts: ≥10 series semanales
- 20 pts: ≥7h de sueño
- 20 pts: ≥1.6g/kg proteína
- 20 pts: ≥4 semanas de consistencia

## ⚠️ Limitaciones conocidas

1. **Rutas absolutas**: Los archivos `train.py` y `predictions.py` usan rutas absolutas de Windows que deben adaptarse
2. **Persistencia en memoria**: Los datos de users/habits se almacenan en listas en memoria (no hay base de datos)
3. **Modelo sintético**: Entrenado con datos generados artificialmente, no datos reales

## 🔧 Mejoras futuras

- [ ] Implementar base de datos (SQLite/PostgreSQL)
- [ ] Agregar autenticación y autorización (JWT)
- [ ] Desplegar en cloud (AWS/GCP/Render)
- [ ] Crear frontend (React/Vue)
- [ ] Implementar sistema de versionado de modelos (MLflow)
- [ ] Agregar más targets (pérdida de grasa, fuerza)
- [ ] Reentrenamiento periódico con datos reales

## 📝 Notas técnicas

### Generación de datos sintéticos
El script `generate_dataset.py` simula usuarios con distribuciones realistas:
- Edad: 18-60 años
- Altura: N(172, 8) cm
- Peso: N(75, 12) kg
- Grasa corporal: N(18, 6)%

### Fórmula de ganancia muscular
```python
base_gain = 0.25 + 0.03*días + 0.01*series + 0.05*(proteína-1.2) + 0.04*(sueño-6)
gain = base_gain × factor_experiencia × factor_calórico
```

Factores de experiencia:
- Novato: 1.3x
- Intermedio: 1.0x
- Avanzado: 0.7x

## 👥 Contribuciones

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea una rama (`git checkout -b feature/mejora`)
3. Commit cambios (`git commit -m 'Agregar nueva feature'`)
4. Push a la rama (`git push origin feature/mejora`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 📧 Contacto

Para preguntas o sugerencias, por favor abre un issue en el repositorio.

---

**Desarrollado con ❤️ usando FastAPI y scikit-learn**   