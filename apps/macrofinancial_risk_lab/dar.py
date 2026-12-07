"""Debt-at-Risk educativo: cuantiles de panel por localizacion y escala.

    d_{i,t+h} = a_i + x'b + (d_i + x'g) e          x = (deuda, condiciones, crecimiento)
    Q(tau)    = a_i + x'b + (d_i + x'g) q(tau)

Sigue los tres pasos de Machado y Santos Silva (2019) que describe Furceri y
otros (2025): efectos fijos para la localizacion, efectos fijos sobre el residuo
absoluto para la escala y cuantiles empiricos del residuo estandarizado.

NO reproduce el trabajo del FMI: usa un panel sintetico, estima las variables
juntas, no ajusta una t asimetrica, no combina densidades con ponderadores fuera
de muestra, no recentra en proyecciones oficiales y no calcula errores estandar.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from statistics import fmean

from . import deuda
from .algebra import resolver_sistema
from .cuantiles import perdida

CUANTILES = (0.05, 0.25, 0.50, 0.75, 0.95)
VARIABLES = ("deuda_bruta_pib_pct", "condiciones_financieras", "crecimiento_real_pct")
ESCALA_MINIMA = 0.25


@dataclass(frozen=True)
class Modelo:
    horizonte: int
    variables: tuple[str, ...]
    localizacion: list[float]
    escala: list[float]
    fijo_localizacion: dict[str, float]
    fijo_escala: dict[str, float]
    q: dict[float, float]
    n: int

    def predecir(self, valores: dict[str, float], pais: str | None = None) -> dict[float, float]:
        """Cuantiles de deuda/PIB a `horizonte` anios. Sin pais: promedio de paises."""
        x = [valores[v] for v in self.variables]
        a = self.fijo_localizacion[pais] if pais else fmean(self.fijo_localizacion.values())
        d = self.fijo_escala[pais] if pais else fmean(self.fijo_escala.values())
        centro = a + sum(b * v for b, v in zip(self.localizacion, x))
        escala = max(ESCALA_MINIMA, d + sum(g * v for g, v in zip(self.escala, x)))
        return {tau: centro + escala * q for tau, q in self.q.items()}


def cuantil(valores: list[float], tau: float) -> float:
    orden = sorted(valores)
    posicion = tau * (len(orden) - 1)
    i = int(posicion)
    resto = posicion - i
    return orden[i] if not resto else orden[i] * (1 - resto) + orden[i + 1] * resto


def pares(filas: list[dict], horizonte: int, hasta: int | None = None) -> list[tuple[dict, float]]:
    """(estado en t, deuda en t+h). Con `hasta`, solo entra lo observado hasta ese anio."""
    if horizonte < 1:
        raise ValueError("el horizonte es de al menos un anio")
    futuro = {(f["pais"], f["anio_indice"]): f["deuda_bruta_pib_pct"] for f in filas}
    salida = []
    for f in filas:
        destino = f["anio_indice"] + horizonte
        if (hasta is None or destino <= hasta) and (f["pais"], destino) in futuro:
            salida.append((f, futuro[(f["pais"], destino)]))
    return salida


def _efectos_fijos(x: list[list[float]], y: list[float], grupos: list[str]):
    miembros: dict[str, list[int]] = {}
    for i, g in enumerate(grupos):
        miembros.setdefault(g, []).append(i)
    k = len(x[0])
    mx = {g: [fmean(x[i][j] for i in ids) for j in range(k)] for g, ids in miembros.items()}
    my = {g: fmean(y[i] for i in ids) for g, ids in miembros.items()}
    xc = [[v - mx[g][j] for j, v in enumerate(fila)] for fila, g in zip(x, grupos)]
    yc = [v - my[g] for v, g in zip(y, grupos)]
    xtx = [[sum(f[i] * f[j] for f in xc) for j in range(k)] for i in range(k)]
    beta = resolver_sistema(xtx, [sum(f[i] * v for f, v in zip(xc, yc)) for i in range(k)])
    fijos = {g: my[g] - sum(b * m for b, m in zip(beta, mx[g])) for g in miembros}
    return beta, fijos


def ajustar(filas: list[dict], horizonte: int = 3, hasta: int | None = None,
            variables: tuple[str, ...] = VARIABLES) -> Modelo:
    muestra = pares(filas, horizonte, hasta)
    if len(muestra) < 10 * (len(variables) + 1):
        raise ValueError("muestra insuficiente para este horizonte")
    x = [[f[v] for v in variables] for f, _ in muestra]
    y = [objetivo for _, objetivo in muestra]
    if not all(isfinite(v) for fila in x for v in fila) or not all(map(isfinite, y)):
        raise ValueError("hay valores ausentes o no finitos")
    grupos = [f["pais"] for f, _ in muestra]

    beta, fijos = _efectos_fijos(x, y, grupos)
    residuos = [yi - fijos[g] - sum(b * v for b, v in zip(beta, fila))
                for fila, yi, g in zip(x, y, grupos)]
    gamma, delta = _efectos_fijos(x, [abs(r) for r in residuos], grupos)
    escalas = [max(ESCALA_MINIMA, delta[g] + sum(c * v for c, v in zip(gamma, fila)))
               for fila, g in zip(x, grupos)]
    estandar = [r / s for r, s in zip(residuos, escalas)]
    return Modelo(horizonte, tuple(variables), beta, gamma, fijos, delta,
                  {tau: cuantil(estandar, tau) for tau in CUANTILES}, len(y))


def riesgo_al_alza(q: dict[float, float]) -> float:
    return q[0.95] - q[0.50]


def riesgo_a_la_baja(q: dict[float, float]) -> float:
    return q[0.50] - q[0.05]


def validar(filas: list[dict], horizonte: int = 3, primer_origen: int = 25,
            variables: tuple[str, ...] = VARIABLES) -> dict[str, float]:
    """Origen movil: en cada anio T solo se usa informacion disponible en T."""
    futuro = {(f["pais"], f["anio_indice"]): f["deuda_bruta_pib_pct"] for f in filas}
    ultimo = max(f["anio_indice"] for f in filas)
    excede, perdidas = [], []
    for origen in range(primer_origen, ultimo - horizonte + 1):
        modelo = ajustar(filas, horizonte, hasta=origen, variables=variables)
        for f in filas:
            if f["anio_indice"] == origen:
                realizado = futuro[(f["pais"], origen + horizonte)]
                p95 = modelo.predecir(f, f["pais"])[0.95]
                excede.append(realizado > p95)
                perdidas.append(perdida(realizado - p95, 0.95))
    if not excede:
        raise ValueError("no hay origenes evaluables")
    return {"pronosticos": len(excede), "excedencia_p95": sum(excede) / len(excede),
            "perdida_p95": fmean(perdidas)}


@dataclass(frozen=True)
class Escenario:
    nombre: str
    condiciones: float
    crecimiento: float
    inflacion: float
    tasa_mercado: float
    balance_primario: float
    ajuste_inicial: float


ESCENARIOS = (
    Escenario("base", 0.0, 3.0, 4.0, 6.5, 0.0, 0.0),
    Escenario("adverso", 1.5, 0.5, 4.0, 8.5, -1.5, 1.0),
    Escenario("severo", 3.0, -2.0, 4.0, 11.0, -3.0, 4.0),
)
DEUDA_INICIAL = 60.0
TASA_INICIAL = 6.0
REFINANCIADO = 0.20


def trayectoria(esc: Escenario, inicial: float = DEUDA_INICIAL, anios: int = 5,
                refinanciado: float = REFINANCIADO) -> list[float]:
    """Identidad contable determinista: no es un cuantil ni tiene probabilidad."""
    camino, tasa = [inicial], TASA_INICIAL
    for t in range(anios):
        tasa = deuda.tasa_efectiva(tasa, esc.tasa_mercado, refinanciado)
        camino.append(deuda.siguiente(
            camino[-1], tasa, esc.crecimiento, esc.inflacion, esc.balance_primario,
            esc.ajuste_inicial if t == 0 else 0.0))
    return camino


def condicionales(filas: list[dict], horizonte: int = 3,
                  inicial: float = DEUDA_INICIAL) -> list[tuple[Escenario, dict[float, float]]]:
    modelo = ajustar(filas, horizonte)
    return [(e, modelo.predecir({"deuda_bruta_pib_pct": inicial,
                                 "condiciones_financieras": e.condiciones,
                                 "crecimiento_real_pct": e.crecimiento})) for e in ESCENARIOS]


def sensibilidad(anios: int = 5) -> list[tuple[str, float, float]]:
    """(cambio, deuda final, diferencia frente al base) en la identidad contable."""
    b = ESCENARIOS[0]
    final = trayectoria(b, anios=anios)[-1]

    def con(**cambios: float) -> Escenario:
        return Escenario(**{**b.__dict__, **cambios})

    casos = (
        ("tasa de mercado +2 pp, refinancia 20 %", trayectoria(con(tasa_mercado=8.5), anios=anios)),
        ("tasa de mercado +2 pp, refinancia 40 %",
         trayectoria(con(tasa_mercado=8.5), anios=anios, refinanciado=0.40)),
        ("crecimiento real -2 pp", trayectoria(con(crecimiento=1.0), anios=anios)),
        ("balance primario -1 pp del PIB", trayectoria(con(balance_primario=-1.0), anios=anios)),
        ("deuda inicial +20 pp del PIB",
         trayectoria(b, inicial=DEUDA_INICIAL + 20, anios=anios)),
    )
    return [(n, c[-1], c[-1] - final) for n, c in casos]


def informe(filas: list[dict], simulaciones: int = 20_000) -> str:
    """Informe para el comite de riesgos del Banco Austral ficticio."""
    from . import analisis, datos, escenarios

    macro = escenarios.evaluar(analisis.estimar(datos.cargar()), simulaciones)
    tres = condicionales(filas)
    partes = [
        "# Banco Austral (ficticio): informe de deuda en riesgo para el comite",
        (
            "> Datos SINTETICOS y modelo educativo. No es un pronostico, no reproduce el\n"
            "> trabajo del FMI y no describe ningun pais ni entidad real."
        ),
        "## 1. Debt-at-Risk a 3 anios (deuda bruta, % del PIB; deuda inicial 60)\n\n"
        "| Escenario | P5 | P25 | P50 | P75 | DaR (P95) | Riesgo al alza P95-P50 |\n"
        "|---|---:|---:|---:|---:|---:|---:|\n"
        + "\n".join(f"| {e.nombre} | " + " | ".join(f"{q[t]:.1f}" for t in CUANTILES)
                    + f" | {riesgo_al_alza(q):.1f} |" for e, q in tres),
        "## 2. DaR segun horizonte (escenario base y severo)\n\n"
        "| Horizonte | DaR base | DaR severo |\n|---:|---:|---:|\n"
        + "\n".join(
            f"| {h} | {r[0][1][0.95]:.1f} | {r[2][1][0.95]:.1f} |"
            for h, r in ((h, condicionales(filas, h)) for h in range(1, 6))),
        "## 3. Identidad contable a 5 anios (no es un cuantil)\n\n"
        "| Escenario | " + " | ".join(f"Anio {t}" for t in range(6)) + " |\n|---|"
        + "---:|" * 6 + "\n"
        + "\n".join(f"| {e.nombre} | " + " | ".join(f"{d:.1f}" for d in trayectoria(e)) + " |"
                    for e in ESCENARIOS),
        "## 4. Sensibilidad de la identidad a 5 anios\n\n"
        "| Cambio sobre el base | Deuda final | Diferencia |\n|---|---:|---:|\n"
        + "\n".join(f"| {n} | {d:.1f} | {x:+.1f} |" for n, d, x in sensibilidad()),
        "## 5. Tres colas que no son la misma\n\n"
        "| Escenario | GaR 5 % del crecimiento | Cambio de spread (pb) | DaR 3 anios "
        "| Perdida del sistema 99 % |\n|---|---:|---:|---:|---:|\n"
        + "\n".join(
            f"| {e.nombre} | {m.gar5:.2f} % | {m.spread_cambio_pb:.0f} | {q[0.95]:.1f} "
            f"| {m.sistema.cuantil:.2%} |" for (e, q), m in zip(tres, macro))
        + "\n\nGaR y spread salen del panel trimestral; DaR, de un panel anual independiente.\n"
        "Se leen lado a lado: no forman una cadena causal ni una probabilidad conjunta.",
        "## 6. Validacion fuera de muestra (origen movil, 3 anios)\n\n"
        "| Modelo | Pronosticos | Excede el P95 | Perdida cuantilica |\n|---|---:|---:|---:|\n"
        + "\n".join(
            f"| {n} | {v['pronosticos']} | {v['excedencia_p95']:.1%} | {v['perdida_p95']:.3f} |"
            for n, v in (("con condiciones y crecimiento", validar(filas)),
                         ("solo deuda inicial",
                          validar(filas, variables=("deuda_bruta_pib_pct",)))))
        + "\n\nLo esperado es 5 %. Las ventanas se solapan y los paises comparten un factor:\n"
        "las observaciones no son independientes.",
        (
            "## 7. Que decide el comite\n\n"
            "| Decision | Activador | Responsable | Que no se concluye |\n|---|---|---|---|\n"
            "| Limite a la exposicion soberana sobre capital | DaR sobre el apetito aprobado "
            "| ALCO | Que haya un nivel de deuda de incumplimiento |\n"
            "| Prueba de refinanciamiento del banco con bonos | Vencimientos soberanos altos "
            "| Tesoreria | Que el spread suba en una cantidad dada |\n"
            "| Revisar el modelo | Excedencias lejos del 5 % | Validacion independiente "
            "| Que un backtest corto lo apruebe |"
        ),
        (
            "## 8. Limitaciones\n\n"
            "- DaR condiciona en pocas variables y no fija un limite de solvencia.\n"
            "- Sin t asimetrica, sin combinacion de densidades ni intervalos de los cuantiles.\n"
            "- DaR no entra mecanicamente en el CET1: requiere supuestos sobre spread y duracion.\n"
            "- Los escenarios severos pueden quedar fuera del rango observado en el panel."
        ),
    ]
    return "\n\n".join(p.rstrip() for p in partes) + "\n"
