# Tablero de deserción estudiantil · UTMACH

Prototipo de la Dirección Estratégica de Transformación Digital de la Academia (DTDA) para la Dirección de Trayectoria y Gestión Académica Estudiantil y la DTIC.

- **Ver:** https://andreerogel1997-bit.github.io/tablero-desercion-utmach/
- **Datos:** `datos.json` (cifras agregadas, sin datos personales). Indicador 19 del CACES (MEEUEP 2023), corte 2026-2, cohortes 2020-1 a 2024-2.

## Alimentarlo con datos nuevos

1. Genere un `datos.json` con la misma estructura (ver `meta.version_contrato`).
2. Opción rápida: en el tablero, botón **Cargar datos nuevos** (solo en ese navegador).
3. Para publicarlo: reemplace `datos.json` y ejecute `python3 construir.py` (incluye los datos en `index.html` para abrirlo sin servidor).

Campos mínimos: `meta`, `bandas`, `estandar`, `institucional`, `cohortes`, `facultades`, `carreras`. Opcionales: `indicador14`, `momento`, `factores`, `alerta`, `pendiente_datos`.

La alerta temprana orienta el acompañamiento; ninguna decisión sobre un estudiante se toma solo con ella (LOPDP, art. 20).
