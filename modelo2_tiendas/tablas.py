"""Arma la tabla lista para agrupar: datos/tabla_tiendas.csv, una fila por tienda con los ultimos 12 meses entregados
(julio 2024 a junio 2025), salvo navidad_2024, alza_evento_nov_2024 y crecimiento_h1_2025, que usan sus propios meses.
Todas las variables salen de los archivos de datos/; se puede cambiar o agregar lo que se quiera.
Uso: python tablas.py [carpeta_datos=datos]"""
import sys
from pathlib import Path
import pandas as pd

AQUI = Path(__file__).resolve().parent
D = Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI / 'datos'
INI, FIN = pd.Timestamp('2024-07-01'), pd.Timestamp('2025-06-01')

t = pd.read_csv(D / 'tiendas.csv').set_index('tienda_id')
v = pd.read_parquet(D / 'ventas_mensuales.parquet')
op = pd.read_parquet(D / 'operacion_mensual.parquet')
h = pd.read_csv(D / 'horario.csv')
v = v[v.mes <= FIN]; op = op[op.mes <= FIN]            # por si la carpeta trae meses posteriores
v12, o12 = v[v.mes >= INI], op[op.mes >= INI]

o = t[['region', 'cluster_comercial', 'metros', 'cajas', 'años_abierta']].copy()
o['venta_anual'] = v12.groupby('tienda_id').venta.sum()
o['venta_m2'] = o.venta_anual / o.metros
fac = o12.groupby('tienda_id').facturas.sum()
o['facturas_dia'] = fac / 365
o['ticket'] = o.venta_anual / fac
o['unidades_factura'] = o12.groupby('tienda_id').unidades.sum() / fac
cv = o12.dropna(subset=['visitantes'])
o['visitantes_dia'] = (cv.groupby('tienda_id').visitantes.sum() / (cv.groupby('tienda_id').size() * 30.4)).round(1)
o['conversion'] = cv.groupby('tienda_id').facturas.sum() / cv.groupby('tienda_id').visitantes.sum()
mix = v12.pivot_table(index='tienda_id', columns='division', values='venta', aggfunc='sum')
for c in mix.columns:
    o[f'mix_{c}'] = mix[c] / mix.sum(axis=1)
o['parte_oferta'] = v12.groupby('tienda_id').venta_en_oferta.sum() / o.venta_anual
o['indice_margen'] = (v12.indice_margen * v12.venta).groupby(v12.tienda_id).sum() / o.venta_anual
for c in ['parte_club_pycca', 'parte_tarjetas', 'parte_efectivo']:
    o[c] = (o12[c] * o12.facturas).groupby(o12.tienda_id).sum() / fac
o['parte_noche'] = h[h.franja == 'noche'].groupby('tienda_id').parte_facturas.sum()
o['parte_fin_semana'] = h[h.dia_semana >= 6].groupby('tienda_id').parte_facturas.sum()
tot = v.groupby(['tienda_id', 'mes']).venta.sum().unstack()
m = lambda a, b: tot[[c for c in tot.columns if pd.Timestamp(a) <= c <= pd.Timestamp(b)]]
o['navidad_2024'] = tot[pd.Timestamp('2024-12-01')] / m('2024-01-01', '2024-10-01').mean(axis=1)
o['alza_evento_nov_2024'] = tot[pd.Timestamp('2024-11-01')] / m('2024-09-01', '2024-10-01').mean(axis=1) - 1
o['crecimiento_h1_2025'] = m('2025-01-01', '2025-06-01').sum(axis=1) / m('2024-01-01', '2024-06-01').sum(axis=1) - 1
num = o.select_dtypes('number').columns
o[num] = o[num].round(4)
o.reset_index().to_csv(D / 'tabla_tiendas.csv', index=False)
print(len(o), 'tiendas |', len(o.columns), 'columnas ->', D / 'tabla_tiendas.csv')
