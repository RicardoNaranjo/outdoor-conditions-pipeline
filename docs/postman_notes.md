# Postman API Exploration Notes (Open-Meteo)

## Endpoint Base
- **URL:** `https://api.open-meteo.com/v1/forecast`
- **Auth:** No requiere API key.

## Parámetros probados (`Query Params`)
| Parámetro | Valor de prueba | Resultado / Notas |
| :--- | :--- | :--- |
| `latitude` | `48.1035` | Miskolc |
| `longitude` | `20.7784` | Miskolc |
| `hourly` | `temperature_2m,precipitation,wind_speed_10m` | Devuelve arreglos paralelos por hora |
| `timezone` | `Europe/Budapest` | Alineado con hora local |

## Casos de prueba realizados
- **Caso OK (`200 OK`):** Respuesta JSON contiene `hourly` y `hourly_units`.
- **Caso error (`400 Bad Request`):** Probar una coordenada inválida o un nombre de variable mal escrito para ver el formato del error.

## Colección exportada
- Guardar el JSON exportado de Postman (sin tokens) en `docs/open_meteo_collection.json`