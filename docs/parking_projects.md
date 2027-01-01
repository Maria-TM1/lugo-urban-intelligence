# Registro de proyectos de aparcamiento

`parking_projects.csv` contiene anuncios o actuaciones agregadas que no deben confundirse con el inventario geográfico de plazas individuales.

- `capacity_announced`: capacidad anunciada en la fuente.
- `status`: estado documental, por ejemplo `announced`, `under_construction` u `operational`.
- `locations_count`: número de localizaciones indicado por la fuente.
- Las coordenadas se incorporarán únicamente en `parking_locations.csv` cuando se verifique cada localización.
- No se repartirá una capacidad total entre ubicaciones mediante una estimación arbitraria.
