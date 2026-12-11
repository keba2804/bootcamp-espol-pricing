"""Tres baselines para agrupar las tiendas, con las calificaciones que se pueden medir con los datos entregados.

  solo_venta          lo que suele pedir la gerencia: tres grupos por venta anual (tercios). Ordena las tiendas, no las agrupa.
  cluster_comercial   el agrupamiento que la cadena usa hoy (columna cluster_comercial: letra por pago con tarjeta x tamano).
  kmeans_todo         K-means con TODAS las variables numericas de tabla_tiendas.csv estandarizadas, k por silueta (3 a 8).

Calificaciones publicas (las ocultas, con jul-dic 2025, las calcula Pycca con el mismo codigo de comun.py):
  utilidad_publica    promedio de la utilidad (comun.utilidad) en tres comportamientos que no se usan para nada mas:
                      navidad_2024, alza_evento_nov_2024 y crecimiento_h1_2025. Si una propuesta usa esas columnas para
                      agrupar, esta calificacion sale optimista: la oculta usa lo que pasa despues.
  explicabilidad      acierto de un arbol de 3 niveles que reproduce los grupos (comun.explicabilidad).
Salidas: grupos_<baseline>.csv (tienda_id, grupo), el formato de entrega.
Uso: python baseline.py [carpeta_datos=datos]"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

from comun import explicabilidad, utilidad, variables_tabla

AQUI = Path(__file__).resolve().parent
D = Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI / 'datos'
t = pd.read_csv(D / 'tabla_tiendas.csv')
PUBLICOS = ['navidad_2024', 'alza_evento_nov_2024', 'crecimiento_h1_2025']
VARS = variables_tabla(t)

grupos = {'solo_venta': pd.qcut(t.venta_anual, 3, labels=['baja', 'media', 'alta']).astype(str),
          'cluster_comercial': t.cluster_comercial}
X = t[VARS].fillna(t[VARS].median())
Z = StandardScaler().fit_transform(X)
sil = {k: silhouette_score(Z, KMeans(k, n_init=20, random_state=7).fit_predict(Z)) for k in range(3, 9)}
k = max(sil, key=sil.get)
grupos['kmeans_todo'] = pd.Series(KMeans(k, n_init=20, random_state=7).fit_predict(Z)).astype(str)
print('kmeans_todo: silueta por k', {kk: round(v, 3) for kk, v in sil.items()}, '-> k =', k)

filas = []
for nombre, g in grupos.items():
    pd.DataFrame({'tienda_id': t.tienda_id, 'grupo': g}).to_csv(AQUI / f'grupos_{nombre}.csv', index=False)
    u = {p: utilidad(g, t[p]) for p in PUBLICOS}
    filas.append({'baseline': nombre, 'grupos': int(pd.Series(g).nunique()), 'utilidad_publica': np.mean(list(u.values())),
                  **{f'util_{p}': x for p, x in u.items()}, 'explicabilidad': explicabilidad(t, g)})
r = pd.DataFrame(filas).set_index('baseline').round(3)
print(r.T.to_string())
