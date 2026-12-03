"""Algebra lineal minima, para no anadir dependencias."""

from __future__ import annotations


def invertir(matriz: list[list[float]]) -> list[list[float]]:
    n = len(matriz)
    a = [list(f) + [1.0 if i == j else 0.0 for j in range(n)] for i, f in enumerate(matriz)]
    for col in range(n):
        pivote = max(range(col, n), key=lambda r: abs(a[r][col]))
        if abs(a[pivote][col]) < 1e-12:
            raise ValueError("matriz singular: hay variables colineales")
        a[col], a[pivote] = a[pivote], a[col]
        divisor = a[col][col]
        a[col] = [v / divisor for v in a[col]]
        for r in range(n):
            if r != col and a[r][col]:
                factor = a[r][col]
                a[r] = [v - factor * w for v, w in zip(a[r], a[col])]
    return [f[n:] for f in a]


def producto(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    columnas = list(zip(*b))
    return [[sum(x * y for x, y in zip(f, c)) for c in columnas] for f in a]


def resolver_sistema(a: list[list[float]], b: list[float]) -> list[float]:
    return [f[0] for f in producto(invertir(a), [[v] for v in b])]
