# Hoja de ruta del proyecto

## Fase 0 — Estructura y trazabilidad

- Repositorio público con README y diccionario de datos.
- Registro de fuentes y fecha de consulta.
- Separación entre datos observados, variables calculadas, supuestos y escenarios.
- Prohibición de introducir datos personales o cifras sin fuente.

**Salida:** estructura actual del repositorio.

## Fase 1 — Inventario geográfico

- Aparcamientos existentes y disuasorios: punto, capacidad, estado y fuente.
- Paradas de autobús: punto, líneas y accesibilidad.
- Equipamientos relevantes: HULA, áreas industriales, centros educativos y administrativos.
- Barrios o unidades espaciales de análisis.

**Salida:** mapa descriptivo y tabla de cobertura.

## Fase 2 — Vivienda

- Definir unidad temporal: mes o trimestre.
- Separar alquiler y compraventa.
- Separar precio total, precio por metro cuadrado y número de anuncios.
- Registrar cambios metodológicos de cada fuente.
- Estimar tendencias con intervalos; no extrapolar automáticamente cinco años.

**Salida:** serie temporal documentada y análisis de estabilidad.

## Fase 3 — Movilidad y aparcamiento

- Calcular distancia y tiempo estimado a paradas y equipamientos.
- Medir cobertura de transporte por barrio.
- Identificar zonas con baja cobertura y posible demanda de aparcamiento disuasorio.
- Comparar capacidad existente con escenarios de capacidad adicional.

**Salida:** mapa de necesidades potenciales, no una decisión urbanística automática.

## Fase 4 — Demanda de transporte

Si se obtienen observaciones repetidas:

- modelar demanda por línea, franja horaria y zona;
- evaluar asociación con frecuencia, espera, tarifa y accesibilidad;
- separar correlación de causalidad;
- validar fuera de muestra.

Si no se obtienen observaciones históricas:

- limitarse a escenarios de sensibilidad;
- publicar los supuestos;
- evitar porcentajes presentados como predicciones reales.

## Fase 5 — Escenarios

Ejemplos:

1. situación de referencia;
2. más frecuencia;
3. menor espera;
4. tarifa reducida;
5. aparcamiento disuasorio conectado;
6. combinación de medidas.

Cada escenario tendrá rango, supuestos, indicadores y limitaciones.

## Criterios de calidad

- Reproducibilidad desde los archivos de datos.
- Cada cifra enlazada a una fuente.
- Pruebas automáticas para esquemas y valores imposibles.
- Métricas adecuadas al problema.
- Explicaciones comprensibles para una audiencia municipal.
- Conclusiones proporcionales a la calidad de los datos.
