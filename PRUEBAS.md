# Pruebas manuales — Sprint 1

Ejecutadas en http://127.0.0.1:8000/docs (pega aquí tus capturas de pantalla).

| # | Endpoint | Cuerpo / ID | Resultado esperado |
|---|---|---|---|
| 1 | GET /estado | — | `redis_conectado: true` |
| 2 | POST /paradas | Parada BUAP (ver abajo) | 201 + ID generado |
| 3 | GET /paradas | — | `total` ≥ 1 |
| 4 | GET /paradas/{id} | ID del paso 2 | 200 con el JSON |
| 5 | PUT /paradas/{id} | `activa: false` | 200 "Parada actualizada" |
| 6 | DELETE /paradas/{id} | ID del paso 2 | 200 "Parada eliminada" |
| 7 | GET /paradas/{id} | ID ya borrado | 404 "Parada no encontrada" |

Cuerpo de ejemplo para POST:
```json
{
  "nombre": "Parada BUAP",
  "colonia": "Los Volcanes",
  "municipio": "Puebla",
  "latitud": 19.0467,
  "longitud": -98.2065,
  "rutas": ["Ruta 4", "Ruta 61"],
  "activa": true
}
```
