# Diccionario inicial de datos

Este archivo define el esquema antes de incorporar datos reales.

## `parking_locations.csv`

| Campo | Tipo | Descripción |
|---|---|---|
| `id` | texto | Identificador estable |
| `name` | texto | Nombre o referencia pública |
| `category` | texto | `public`, `private`, `park_and_ride`, `projected` |
| `capacity` | número | Plazas conocidas; vacío si no está publicado |
| `status` | texto | `existing`, `projected`, `unknown` |
| `source` | texto | Fuente documental |
| `latitude` | número | Latitud |
| `longitude` | número | Longitud |

## `transit_observations.csv`

| Campo | Tipo | Descripción |
|---|---|---|
| `date` | fecha | Día o mes de observación |
| `route_id` | texto | Línea o servicio |
| `stop_id` | texto | Parada, si existe |
| `boardings` | número | Subidas observadas |
| `headway_minutes` | número | Intervalo medio |
| `fare_eur` | número | Precio aplicable |
| `source` | texto | Fuente |

## `housing_observations.csv`

| Campo | Tipo | Descripción |
|---|---|---|
| `date` | fecha | Mes de observación |
| `area` | texto | Barrio o zona |
| `operation` | texto | `rent` o `sale` |
| `listings` | número | Número de anuncios observados |
| `price_m2` | número | Precio por metro cuadrado |
| `source` | texto | Fuente |

## Separación de evidencias

- **Observado:** procede directamente de una fuente.
- **Derivado:** calculado a partir de datos observados.
- **Supuesto:** decisión de modelado que debe poder cambiarse.
- **Escenario:** resultado de simular una combinación de supuestos.
