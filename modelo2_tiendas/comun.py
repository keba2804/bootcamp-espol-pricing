"""Comun al reto de clustering de tiendas: variables, transformaciones y las tres calificaciones.

Calificaciones de un agrupamiento (una fila por tienda con su grupo):
  1. Utilidad: Comercial usa el grupo para estimar lo que no ve de una tienda con lo que hacen las otras tiendas de su grupo.
     Para cada objetivo y, la prediccion de la tienda i es el promedio de y en las OTRAS tiendas de su grupo (dejando fuera a i);
     se compara con el promedio de toda la cadena: utilidad = 1 - error del grupo / error de la cadena (como un R2).
     Un grupo de una sola tienda no aporta (se usa el promedio de la cadena). 0 = el grupo no ayuda; 1 = lo explica todo.
  2. Explicabilidad: que tan bien un arbol de decision de 3 niveles, con las variables de tabla_tiendas.csv, reproduce los
     grupos (acierto en validacion cruzada de 5 partes). Si el arbol no los reproduce, a Comercial no se le pueden explicar.
  3. Acierto (solo Pycca, con los perfiles ocultos del simulador): ARI.
"""
from pathlib import Path
import numpy as np
import pandas as pd

AQUI = Path(__file__).resolve().parent
DIVISIONES = ['HOGAR', 'ELECTRO', 'MUEBLES', 'JUGUETES', 'NAVIDAD', 'OTROS']
MIN_GRUPOS, MAX_GRUPOS = 3, 8


def utilidad(grupo, y):
    """1 - SSE(promedio del grupo sin la tienda) / SSE(promedio de la cadena sin la tienda). y puede traer vacios."""
    d = pd.DataFrame({'g': np.asarray(grupo), 'y': np.asarray(y, float)}).dropna()
    n, tot = len(d), d.y.sum()
    cadena = (tot - d.y) / (n - 1)
    s, c = d.groupby('g').y.transform('sum'), d.groupby('g').y.transform('count')
    pred = np.where(c > 1, (s - d.y) / (c - 1).clip(lower=1), cadena)
    return float(1 - ((d.y - pred) ** 2).sum() / ((d.y - cadena) ** 2).sum())


def explicabilidad(tabla, grupo, columnas=None, semilla=7):
    """Acierto promedio (validacion cruzada estratificada de 5 partes) de un arbol de profundidad 3 que predice el grupo."""
    from sklearn.model_selection import StratifiedKFold, cross_val_score
    from sklearn.tree import DecisionTreeClassifier
    X = tabla[columnas or variables_tabla(tabla)]
    X = X.fillna(X.median(numeric_only=True))
    g = pd.Series(np.asarray(grupo))
    vc = g.value_counts()
    k = int(min(5, vc.min())) if vc.min() >= 2 else 2
    cv = StratifiedKFold(k, shuffle=True, random_state=semilla)
    g2 = g.where(g.map(vc) >= k, '_chicos')        # grupos con menos tiendas que partes: juntos (bajan el acierto)
    return float(cross_val_score(DecisionTreeClassifier(max_depth=3, random_state=semilla), X, g2, cv=cv).mean())


def variables_tabla(tabla):
    """Variables numericas de tabla_tiendas.csv que se pueden usar para agrupar (no el codigo ni las categoricas)."""
    return [c for c in tabla.select_dtypes('number').columns if c not in ('tienda_id',)]
