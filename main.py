import os
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

# 1) Configuración desde el entorno (NO hardcodear)
API_KEY = os.environ.get("API_KEY", "")
MOSTRAR_DOCS = os.environ.get("MOSTRAR_DOCS", "1")  # "0" oculta /docs

# 2) Oculta docs en producción si MOSTRAR_DOCS != "1"
docs_url = "/docs" if MOSTRAR_DOCS == "1" else None
app = FastAPI(title="API IA U3", docs_url=docs_url, redoc_url=None)

# 3) Entrenamiento del modelo al arranque
iris = load_iris()
MODELO = LogisticRegression(max_iter=200).fit(iris.data, iris.target)
CLASES = iris.target_names

class Flor(BaseModel):
    largo_sepalo: float
    ancho_sepalo: float
    largo_petalo: float
    ancho_petalo: float

# 4) Valida la llave recibida en el header
def validar_key(x_api_key):
    if not x_api_key:
        raise HTTPException(status_code=401, detail="Falta x-api-key")
    if x_api_key != API_KEY:
        raise HTTPException(status_code=403, detail="API Key invalida")

# 5) Endpoint público para Health Check
@app.get("/health")
def health():
    return {"estado": "ok"}

# 6) Endpoint protegido que exige la API Key
@app.post("/predict")
def predict(flor: Flor, x_api_key: str = Header(default=None)):
    validar_key(x_api_key)
    entrada = [[
        flor.largo_sepalo,
        flor.ancho_sepalo,
        flor.largo_petalo,
        flor.ancho_petalo
    ]]
    i = int(MODELO.predict(entrada)[0])
    return {"clase": str(CLASES[i])}