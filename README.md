# 🚌 Rutas Puebla — Sprint 1

API REST (FastAPI) para administrar paradas de transporte público de Puebla, con
persistencia en **Redis Cloud** (clave-valor / JSON), frontend en HTML + CSS + JS y
mapa interactivo con **Leaflet / OpenStreetMap**.

## Requisitos
- Python 3.11+
- Una base de datos en Redis Cloud (endpoint, usuario y contraseña)

## Instalación
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Configuración
1. Copia `.env.example` como `.env`.
2. Reemplaza con los datos de tu base en Redis Cloud:
```
REDIS_URL=rediss://default:TU_PASSWORD@TU_HOST:PUERTO
```
> `rediss://` (con doble “s”) activa la conexión segura TLS. **No subas `.env` a GitHub** (ya está en `.gitignore`).

## Ejecución
```bash
uvicorn app.main:app --reload
```
- Aplicación web: http://127.0.0.1:8000/
- Swagger: http://127.0.0.1:8000/docs
- Estado de Redis (PING): http://127.0.0.1:8000/estado

## Endpoints
| Método | Ruta | Acción |
|---|---|---|
| POST | `/paradas` | Crear parada |
| GET | `/paradas` | Listar paradas |
| GET | `/paradas/{id}` | Obtener una parada |
| PUT | `/paradas/{id}` | Actualizar parada |
| DELETE | `/paradas/{id}` | Eliminar parada |

Cada parada se guarda con la clave `parada:{id}` (ej. `parada:pue-001`) como documento JSON.

## Estructura
```
rutas-puebla/
├── app/ (main.py, database.py, models.py, routes.py)
├── static/ (index.html, styles.css, app.js)
├── .env.example
├── requirements.txt
└── README.md
```

## Pruebas manuales (Swagger)
Ver `PRUEBAS.md`.
