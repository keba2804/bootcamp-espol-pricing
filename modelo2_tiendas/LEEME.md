# Reto 2: tipos de tienda (clustering)

Datos sintéticos para Coding Bootcamps de ESPOL. Preparado por el equipo de inteligencia de negocios de Pycca, diciembre de 2026.

**Para empezar:** abre los notebooks, que vienen ejecutados, con gráficos y resultados:
1. `01_datos.ipynb`: qué hay en los datos y qué trampas tienen.
2. `02_clusters.ipynb`: los baselines, cómo se califican y cómo explicar un grupo a negocio.

Se pueden volver a correr con `pip install pandas pyarrow scikit-learn matplotlib jupyter`.

## El problema de negocio

Pycca es una cadena de retail ecuatoriana (hogar, electro, muebles, juguetes, Navidad). Sus tiendas no son iguales:
- unas son enormes y otras de barrio;
- en unas casi todo se vende con el crédito Club Pycca y en otras con tarjeta;
- unas viven del hogar y otras del electro;
- unas explotan en Navidad o en las promociones de noviembre y otras casi no.

El área **Comercial** necesita grupos de tiendas para **todo**:
- qué surtido mandar a cada tienda;
- qué meta poner;
- dónde empujar una promoción;
- cuánto mandar para la temporada.

Hoy usa un agrupamiento sencillo: una letra por cómo paga la gente y una talla por la venta (`cluster_comercial`). Queremos grupos que sirvan mejor y que **se puedan explicar**.

**Lo que ya pasó una vez:** en la empresa se intentó un K-means con unas 10 variables, mostrado con PCA. La gerencia no entendió por qué ciertas tiendas quedaban juntas ("si venden distinto, no son iguales"), fue pidiendo quitar variables y terminó con un orden de tiendas por venta que nunca se usó. Un agrupamiento que no se puede explicar no se usa, por bueno que sea. Por eso aquí **la explicación también se califica**.

## Los datos (carpeta `datos/`)

**Son sintéticos.** Es una cadena ficticia de **240 tiendas**, calibrada con las tiendas físicas de Pycca: tamaños, mezcla de venta, medios de pago, horarios, estacionalidad y la relación entre todo eso. Ninguna tienda, monto ni margen es real:
- el dinero va en otra escala;
- el margen va solo como índice (100 = promedio de la cadena).

Cada columna está descrita en `DICCIONARIO_DATOS.md`.

| Archivo | Qué tiene |
|---|---|
| `tiendas.csv` | Una fila por tienda: región, metros, cajas, años abierta y el `cluster_comercial` que usa hoy la cadena. |
| `ventas_mensuales.parquet` | Venta por tienda × mes × división (hogar, electro, muebles, juguetes, Navidad, otros), de **enero 2024 a junio 2025**, con la parte vendida en oferta y el índice de margen. |
| `operacion_mensual.parquet` | Por tienda × mes: facturas, unidades, **visitantes** (contador de personas en la puerta; 29 tiendas no tienen contador y algunos meses faltan) y la parte de la venta pagada con Club Pycca, tarjetas, efectivo y otros. |
| `horario.csv` | Qué parte de las facturas de cada tienda cae en cada día de la semana y franja (mañana, tarde, noche). |
| `tabla_tiendas.csv` | **La tabla lista:** una fila por tienda con 27 variables de los últimos 12 meses (jul-2024 a jun-2025): tamaño, productividad, tráfico y conversión, mezcla, oferta, margen, pagos, horario y tres comportamientos (Navidad 2024, alza en el evento de noviembre 2024 y crecimiento del primer semestre 2025). |

`tablas.py` arma `tabla_tiendas.csv` con los otros cuatro archivos; se puede rehacer o ampliar.

## La tarea

1. Agrupar las 240 tiendas con un método no supervisado (K-means, jerárquico, mezclas gaussianas, K-medoids, K-prototypes...). **Entre 3 y 8 grupos:** Comercial no puede manejar más.
2. Ponerle **nombre** a cada grupo y describirlo en palabras de negocio.

## Cómo se califica

Un agrupamiento no tiene una "respuesta correcta" a la vista, así que se califica por tres lados:

| Nota | Qué mide | Cómo |
|---|---|---|
| **Utilidad** | ¿Sirve el grupo para anticipar lo que hará una tienda? | Pycca guardó lo que pasó de **julio a diciembre de 2025** (no viene en los datos), con cuatro usos de Comercial: **metas** (crecimiento del segundo semestre), **temporada** (Navidad 2025), **promociones** (alza en el evento de noviembre 2025) y **surtido** (venta por m² de una colección nueva que ninguna tienda tenía). Para cada tienda se predice con el promedio de las **otras** tiendas de su grupo y se compara con el promedio de toda la cadena: 0 = el grupo no ayuda, 1 = lo explica todo. Es `utilidad()` en `comun.py`. |
| **Explicabilidad** | ¿Se puede explicar con reglas simples? | Un árbol de decisión de **3 niveles** con las variables de `tabla_tiendas.csv` intenta reproducir sus grupos (acierto en validación cruzada). Es `explicabilidad()` en `comun.py`. |
| **Acierto** | ¿Encontraron los tipos de tienda reales? | El simulador le dio a cada tienda un tipo que **no viene en los datos**. Se compara con el **ARI**: 0 es como agrupar al azar y 1 es recuperarlos exactamente. No importa cómo llamen a los grupos ni cuántos sean. |

Con los datos entregados pueden calcular una **utilidad pública** con tres comportamientos que sí vienen: Navidad 2024, alza en noviembre 2024 y crecimiento del primer semestre 2025. Lo hace `baseline.py`. Es una guía. Si usan esas columnas para agrupar, sale optimista; la nota de verdad es la oculta.

### Baselines a superar (`baseline.py`)

| Baseline | Grupos | Acierto (ARI) | Utilidad oculta | Explicabilidad |
|---|---|---|---|---|
| **Solo venta:** tres grupos por venta anual (lo que suele pedir la gerencia) | 3 | 0,15 | 0,07 | 1,00 |
| **Cluster comercial actual:** letra por pago con tarjeta × talla por venta | 11 (fuera del rango) | 0,18 | 0,22 | 0,82 |
| **K-means con todo:** las 25 variables numéricas estandarizadas, k por silueta | 3 | 0,36 | 0,23 | 0,80 |

"Solo venta" es perfectamente explicable y casi inútil. "K-means con todo" es mejor, pero todavía está lejos: con estos datos se puede pasar de 0,7 de acierto y de 0,45 de utilidad.

## Lo que hay que tener en cuenta

- **El tamaño se come todo.** Venta, metros, cajas, facturas y visitantes son casi la misma variable. Si entran todas, el agrupamiento solo ordena por tamaño.
- **Las partes suman 1.** La mezcla por división y los medios de pago son proporciones: si una sube, otra baja. Conviene pensar cómo tratarlas: por ejemplo, con log-cocientes o eligiendo solo algunas.
- **Más variables no es mejor.** Varias son ruido o casi no varían entre tiendas.
- **La silueta y el codo no deciden solos.** Elijan el número de grupos también por estabilidad (¿salen los mismos grupos con otra muestra de tiendas?) y por utilidad.
- **Datos faltantes.** 29 tiendas no tienen contador de personas y hay meses sueltos sin dato.
- **Costa y Sierra** tienen el regreso a clases en meses distintos (marzo-abril y agosto-septiembre).
- **No muestren PCA a negocio.** Sus ejes no significan nada para Comercial. Sí sirven:
  - una tabla de perfiles en índices ("120 = vende 20 % más hogar que el promedio");
  - la **tienda típica** de cada grupo (la más cercana a su centro);
  - las reglas del árbol ("si más del 30 % es hogar y paga con tarjeta, es tipo X").

## Entrega

1. `grupos.csv` con `tienda_id` y `grupo` para las 240 tiendas, como `grupos_kmeans_todo.csv`.
2. Una **ficha por grupo**:
   - nombre;
   - tres rasgos como máximo, en índices;
   - la tienda típica;
   - para qué le sirve a Comercial: surtido, metas, promociones o temporada.
3. Una presentación de **10 minutos** para Comercial, **sin PCA**, que explique por qué dos tiendas quedaron juntas.

## Cómo correr

```
pip install pandas pyarrow scikit-learn matplotlib jupyter
python tablas.py      # rehace datos/tabla_tiendas.csv
python baseline.py    # los tres baselines y sus notas públicas -> grupos_*.csv
```
