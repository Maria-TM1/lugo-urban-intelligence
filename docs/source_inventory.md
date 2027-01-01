# Inventario inicial de fuentes

Fecha de registro: 2027-01-01  
Estado: inventario preliminar; cada fuente deberá descargarse, comprobarse y registrar su fecha de consulta antes de incorporarla al análisis.

## Fuentes prioritarias

| ID | Tema | Fuente | Uso previsto | Estado |
|---|---|---|---|---|
| SRC-001 | Datos municipales | [Portal de datos abiertos de Lugo](https://datosabertos.lugo.gal/) | Localizar datasets de movilidad, aparcamiento, población, equipamientos y cartografía | Pendiente de catálogo |
| SRC-002 | Aparcamiento | [Concello de Lugo: aparcamientos disuasorios](https://concellodelugo.gal/es/noticias/el-ayuntamiento-ofertara-293-nuevas-plazas-de-estacionamiento-en-aparcamientos-disuasorios) | Contrastar localizaciones, capacidad y planificación municipal | Pendiente de extracción |
| SRC-003 | Aparcamiento | [Concello de Lugo: aparcamiento disuasorio de O Ceao](https://concellodelugo.gal/es/noticias/avanzan-las-obras-del-aparcamiento-disuasorio-de-o-ceao-un-proyecto-estrategico-para) | Añadir un caso concreto y separar plazas anunciadas de plazas operativas | Pendiente de extracción |
| SRC-004 | Planificación urbana | [Plan de Acción de la Agenda Urbana de Lugo](https://axendaurbana.lugo.gal/wp-content/pdf/plan-accion-aul.pdf) | Identificar indicadores, objetivos y actuaciones relacionadas con movilidad y vivienda | Pendiente de lectura |
| SRC-005 | Transporte | Portal y canales oficiales del transporte urbano de Lugo | Paradas, líneas, frecuencias, tarifas, incidencias y cambios de servicio | Pendiente de localizar dataset descargable |
| SRC-006 | Vivienda | Fuentes públicas de precios y oferta inmobiliaria | Construir una serie temporal reproducible de alquiler y compraventa | Pendiente de definir metodología y licencia |

## Reglas de incorporación

1. No se introducirán cifras en `data/` solo porque aparezcan en una noticia: se conservará la URL, la fecha, la unidad y el contexto.
2. Una plaza anunciada, en obra u operativa tendrá estados distintos; no se mezclarán.
3. Los precios de portales inmobiliarios se tratarán como oferta observada, no como precio oficial de transacción.
4. Las predicciones a cinco años serán escenarios con intervalos y supuestos explícitos, nunca una promesa puntual.
5. Se comprobarán licencias, límites de uso, posibles datos personales y sesgos de cobertura antes de publicar los datos.

## Próxima tarea técnica

Crear un primer conjunto mínimo y manual de aparcamientos con geometría, capacidad, estado y fuente, y después añadir una capa de paradas de transporte. La primera versión será descriptiva; la simulación se añadirá únicamente cuando existan datos temporales suficientes.
