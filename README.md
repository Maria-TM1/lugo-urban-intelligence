# Lugo Urban Intelligence

Proyecto de inteligencia territorial para analizar vivienda, aparcamiento y transporte público en Lugo.

## Objetivo

Construir un sistema reproducible que combine datos públicos, análisis geoespacial, series temporales y simulación de escenarios para responder:

- dónde existe presión de aparcamiento y necesidad de garajes;
- dónde tendría sentido estudiar un aparcamiento disuasorio;
- cómo cambia la demanda potencial de transporte público con el tiempo de espera, el precio y la accesibilidad;
- cómo evolucionan los precios y la oferta de vivienda.

El proyecto no pretende sustituir una decisión municipal ni producir predicciones exactas a cinco años. Ofrece evidencia, intervalos y escenarios explicables.

## Estado actual

**Fase 0 — esqueleto reproducible.** Todavía no contiene datos reales ni resultados. No se deben interpretar los archivos de ejemplo como observaciones del Ayuntamiento.

## Módulos previstos

1. `housing`: oferta y precios de vivienda.
2. `parking`: plazas, garajes y déficit estimado.
3. `transit`: accesibilidad y demanda potencial de transporte público.
4. `scenarios`: comparación de frecuencia, precio y aparcamientos disuasorios.
5. `app`: mapa y dashboard.

## Principios metodológicos

- Usar primero fuentes oficiales y documentar la fecha de descarga.
- Separar datos observados, supuestos y resultados modelados.
- Validar las series temporales respetando el orden cronológico.
- No presentar correlaciones como efectos causales.
- Trabajar con datos agregados y evitar información personal.

## Próximo paso

Inventariar las fuentes oficiales de Lugo y cargar la primera capa cartográfica de aparcamientos y transporte.
