# Diccionario de datos: tipos de tienda (clustering)

Todos los datos son **sintéticos**: una cadena ficticia de 240 tiendas calibrada con las tiendas físicas de Pycca. Ninguna tienda, monto ni margen es real: el dinero va en otra escala y el margen solo como índice (100 = promedio de la cadena). Los meses van de enero 2024 a junio 2025.

## `datos/tiendas.csv`

Una fila por tienda. **240 filas.**

| Columna | Tipo | Descripción | Rango o valores | Vacíos | Ejemplo |
| --- | --- | --- | --- | --- | --- |
| `tienda_id` | texto | Código de la tienda (T001 a T240). | 240 valores distintos |  | T001 |
| `metros` | decimal | Metros cuadrados de sala de venta. | 290,00 a 3.750,00 |  | 1.200,00 |
| `años_abierta` | decimal | Años desde que abrió la tienda. | 0,60 a 30,00 |  | 26,50 |
| `cajas` | entero | Número de cajas registradoras. | 2 a 25 |  | 7 |
| `region` | texto | Guayaquil, Quito, Provincia Costa o Provincia Sierra. En la Costa el regreso a clases es en marzo-abril; en la Sierra, en agosto-septiembre. | Guayaquil, Provincia Costa, Provincia Sierra, Quito |  | Quito |
| `cluster_comercial` | texto | Agrupamiento que usa hoy la cadena: letra por el pago con tarjeta (A = más tarjeta, C = más Club Pycca) y talla por la venta anual (S, M, L, XL). | AL, AM, AS, BL, BM, BS, BXL, CL, CM, CS, CXL |  | BS |

## `datos/ventas_mensuales.parquet`

Venta de cada tienda por mes y división. **25.920 filas.**

| Columna | Tipo | Descripción | Rango o valores | Vacíos | Ejemplo |
| --- | --- | --- | --- | --- | --- |
| `tienda_id` | texto | Código de la tienda. | 240 valores distintos |  | T001 |
| `mes` | fecha | Primer día del mes. | 01/01/2024 a 01/06/2025 |  | 2024-01-01 |
| `division` | texto | HOGAR, ELECTRO, MUEBLES, JUGUETES, NAVIDAD u OTROS. | ELECTRO, HOGAR, JUGUETES, MUEBLES, NAVIDAD, OTROS |  | HOGAR |
| `venta` | decimal | Venta sin IVA del mes (escala sintética). | 0,40 a 437.109,38 |  | 30.401,62 |
| `venta_en_oferta` | decimal | Parte de la venta que se hizo con precio de oferta (misma escala). | 0,17 a 256.466,07 |  | 5.781,11 |
| `indice_margen` | decimal | Margen de la división en esa tienda y mes como índice: 100 = margen promedio de la cadena. | 61,80 a 144,20 |  | 118,50 |

## `datos/operacion_mensual.parquet`

Operación de cada tienda por mes. **4.320 filas.**

| Columna | Tipo | Descripción | Rango o valores | Vacíos | Ejemplo |
| --- | --- | --- | --- | --- | --- |
| `tienda_id` | texto | Código de la tienda. | 240 valores distintos |  | T001 |
| `mes` | fecha | Primer día del mes. | 01/01/2024 a 01/06/2025 |  | 2024-01-01 |
| `facturas` | entero | Número de facturas (compras) del mes. | 394 a 26.099 |  | 1727 |
| `unidades` | entero | Unidades vendidas en el mes. | 1.864 a 137.202 |  | 7759 |
| `visitantes` | entero | Personas que entraron a la tienda (contador en la puerta). Vacío si la tienda no tiene contador (29 tiendas) o si ese mes no hubo dato. | 1.082 a 297.662 | 15% | 11926 |
| `parte_club_pycca` | decimal | Parte de la venta pagada con el crédito Club Pycca. | 0,30 a 0,90 |  | 0,62 |
| `parte_tarjetas` | decimal | Parte pagada con tarjetas de bancos. | 0,05 a 0,61 |  | 0,30 |
| `parte_efectivo` | decimal | Parte pagada en efectivo. | 0,03 a 0,19 |  | 0,07 |
| `parte_otros` | decimal | Parte pagada con otros medios (notas de crédito, bonos). Las cuatro partes suman 1. | 0,00 a 0,03 |  | 0,01 |

## `datos/horario.csv`

Patrón de horario de cada tienda en los últimos 12 meses: una fila por tienda, día de la semana y franja. **5.040 filas.**

| Columna | Tipo | Descripción | Rango o valores | Vacíos | Ejemplo |
| --- | --- | --- | --- | --- | --- |
| `tienda_id` | texto | Código de la tienda. | 240 valores distintos |  | T001 |
| `dia_semana` | entero | Día de la semana: 1 = lunes, 7 = domingo. | 1 a 7 |  | 1 |
| `franja` | texto | mañana (antes de las 12:00), tarde (12:00 a 17:59) o noche (desde las 18:00). | mañana, noche, tarde |  | mañana |
| `parte_facturas` | decimal | Parte de las facturas de la tienda en ese día y franja. Suman 1 por tienda. | 0,01 a 0,16 |  | 0,02 |

## `datos/tabla_tiendas.csv`

Tabla lista para agrupar (la arma tablas.py): una fila por tienda con los últimos 12 meses entregados (julio 2024 a junio 2025). **240 filas.**

| Columna | Tipo | Descripción | Rango o valores | Vacíos | Ejemplo |
| --- | --- | --- | --- | --- | --- |
| `tienda_id` | texto | Código de la tienda. | 240 valores distintos |  | T001 |
| `region` | texto | Región (de tiendas.csv). | Guayaquil, Provincia Costa, Provincia Sierra, Quito |  | Quito |
| `cluster_comercial` | texto | Agrupamiento actual (de tiendas.csv). Es un baseline: no usarlo para agrupar. | AL, AM, AS, BL, BM, BS, BXL, CL, CM, CS, CXL |  | BS |
| `metros` | decimal | Metros cuadrados. | 290,00 a 3.750,00 |  | 1.200,00 |
| `cajas` | entero | Cajas registradoras. | 2 a 25 |  | 7 |
| `años_abierta` | decimal | Años abierta. | 0,60 a 30,00 |  | 26,50 |
| `venta_anual` | decimal | Venta de los 12 meses (escala sintética). | 275.744,33 a 10.080.621,56 |  | 934.692,67 |
| `venta_m2` | decimal | Venta anual por metro cuadrado. | 454,97 a 5.193,13 |  | 778,91 |
| `facturas_dia` | decimal | Facturas por día. | 18,52 a 482,43 |  | 78,96 |
| `ticket` | decimal | Venta promedio por factura. | 27,31 a 71,24 |  | 32,43 |
| `unidades_factura` | decimal | Unidades promedio por factura. | 3,04 a 6,80 |  | 4,51 |
| `visitantes_dia` | decimal | Personas que entran por día. Vacío sin contador. | 52,60 a 5.518,60 | 12% | 580,60 |
| `conversion` | decimal | Facturas / visitantes: qué parte de quienes entran compra. Vacío sin contador. | 0,06 a 0,36 | 12% | 0,14 |
| `mix_ELECTRO` | decimal | Parte de la venta en electro. | 0,07 a 0,57 |  | 0,17 |
| `mix_HOGAR` | decimal | Parte en hogar. | 0,20 a 0,63 |  | 0,47 |
| `mix_JUGUETES` | decimal | Parte en juguetes. | 0,01 a 0,14 |  | 0,03 |
| `mix_MUEBLES` | decimal | Parte en muebles. | 0,11 a 0,36 |  | 0,21 |
| `mix_NAVIDAD` | decimal | Parte en Navidad. | 0,01 a 0,16 |  | 0,10 |
| `mix_OTROS` | decimal | Parte en otras divisiones. Las seis suman 1. | 0,00 a 0,09 |  | 0,02 |
| `parte_oferta` | decimal | Parte de la venta hecha con precio de oferta. | 0,25 a 0,51 |  | 0,29 |
| `indice_margen` | decimal | Margen de la tienda como índice (100 = promedio de la cadena). | 74,07 a 126,24 |  | 110,17 |
| `parte_club_pycca` | decimal | Parte de la venta pagada con Club Pycca. | 0,32 a 0,89 |  | 0,64 |
| `parte_tarjetas` | decimal | Parte pagada con tarjetas. | 0,05 a 0,59 |  | 0,28 |
| `parte_efectivo` | decimal | Parte pagada en efectivo. | 0,03 a 0,18 |  | 0,07 |
| `parte_noche` | decimal | Parte de las facturas desde las 18:00. | 0,14 a 0,37 |  | 0,22 |
| `parte_fin_semana` | decimal | Parte de las facturas en sábado y domingo. | 0,36 a 0,45 |  | 0,41 |
| `navidad_2024` | decimal | Venta de diciembre 2024 frente al promedio mensual de enero a octubre 2024 (2 = el doble). | 1,42 a 2,89 |  | 2,07 |
| `alza_evento_nov_2024` | decimal | Cuánto subió la venta en noviembre 2024 (evento promocional) frente al promedio de septiembre y octubre (0,5 = 50 % más). | 0,08 a 1,17 |  | 0,42 |
| `crecimiento_h1_2025` | decimal | Crecimiento de la venta de enero-junio 2025 frente a enero-junio 2024. | -0,10 a 0,15 |  | 0,00 |

## Qué se entrega

Un `grupos.csv` con `tienda_id` y `grupo` para las 240 tiendas (entre 3 y 8 grupos), una ficha por grupo y una presentación para Comercial. La utilidad se califica con lo que pasó de julio a diciembre de 2025, que no viene en los datos.
