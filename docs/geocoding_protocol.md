# Protocolo de geocodificación

Las ocho localizaciones se geocodificarán como direcciones de Lugo, conservando el texto original y la respuesta obtenida.

## Campos mínimos

- `location_name_original`
- `query_sent`
- `latitude`
- `longitude`
- `display_name_returned`
- `provider`
- `retrieved_at`
- `confidence`
- `manual_review`

## Reglas

1. No usar una coordenada aproximada sin marcarla como aproximada.
2. Comprobar que la respuesta pertenece al municipio de Lugo.
3. Revisar manualmente las coincidencias ambiguas, especialmente “Avenida Vila Verde”, “Ronda Xosé Castiñeira” y “Rúa San Xillao”.
4. Guardar la consulta y la respuesta textual para reproducibilidad.
5. Respetar los límites de uso y atribución del proveedor de geocodificación.
6. No geocodificar parcelas privadas con mayor precisión de la necesaria para el análisis público.

## Estado actual

Las coordenadas permanecen pendientes. El PDF municipal solo proporciona un plano de ubicación, no coordenadas numéricas.
