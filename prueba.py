import requests

BASE = "https://TU-SERVICIO.onrender.com"
LLAVE = "TU-API-KEY-DE-RENDER"             

flor = {
    "largo_sepalo": 6.7,
    "ancho_sepalo": 3.1,
    "largo_petalo": 4.7,
    "ancho_petalo": 1.5
}

# Caso 1: Sin llave (esperado: 401)
r1 = requests.post(f"{BASE}/predict", json=flor, timeout=15)
print("Sin llave ->", r1.status_code)

# Caso 2: Llave incorrecta (esperado: 403)
r2 = requests.post(f"{BASE}/predict", json=flor, headers={"x-api-key": "llave-mala"}, timeout=15)
print("Llave mala ->", r2.status_code)

# Caso 3: Llave correcta (esperado: 200 + predicción)
r3 = requests.post(f"{BASE}/predict", json=flor, headers={"x-api-key": LLAVE}, timeout=15)
print("Llave buena ->", r3.status_code, r3.json())