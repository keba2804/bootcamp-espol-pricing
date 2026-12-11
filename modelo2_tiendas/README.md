# Modelo 2 · Tipos de tienda (clustering)

Material del reto de machine learning que el equipo de inteligencia de negocios de Pycca propone a Coding Bootcamps de ESPOL (diciembre de 2026).

**Todos los datos son sintéticos.** Es una cadena ficticia de 240 tiendas: ninguna tienda, monto ni margen es real.

## Por dónde empezar

1. Lee [`LEEME.md`](LEEME.md): el problema de negocio, los datos, la tarea, cómo se califica y qué se entrega.
2. Revisa [`DICCIONARIO_DATOS.md`](DICCIONARIO_DATOS.md): cada columna de cada archivo.
3. Abre los notebooks, que vienen ejecutados:
   - `01_datos.ipynb`: qué hay en los datos y qué trampas tienen;
   - `02_clusters.ipynb`: los baselines, cómo se califican y cómo explicar un grupo a negocio.
4. Corre el baseline:

   ```
   pip install pandas pyarrow scikit-learn matplotlib jupyter
   python tablas.py
   python baseline.py
   ```

## Contenido

| Archivo | Qué es |
| --- | --- |
| `LEEME.md` | El reto completo |
| `DICCIONARIO_DATOS.md` | Cada columna de cada archivo: tipo, descripción, rango, vacíos y ejemplo |
| `01_datos.ipynb`, `02_clusters.ipynb` | Notebooks ejecutados, con gráficos |
| `comun.py` | Carga de datos y las notas de utilidad y explicabilidad |
| `tablas.py` | Arma `datos/tabla_tiendas.csv` con los otros archivos |
| `baseline.py` | Los tres baselines a superar |
| `grupos_*.csv` | Los grupos de cada baseline, con el formato de la entrega |
| `estilo.py` | Estilo de los gráficos |
| `validacion.csv` | Comparación sintético frente a real de cada variable |
| `datos/` | `tiendas.csv`, `ventas_mensuales.parquet`, `operacion_mensual.parquet`, `horario.csv` y `tabla_tiendas.csv` |

Lo que pasó de julio a diciembre de 2025 y el tipo real de cada tienda no están aquí: con ellos se califican los agrupamientos entregados.
