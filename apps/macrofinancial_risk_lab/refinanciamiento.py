"""Motor anual de refinanciamiento soberano por instrumentos (contabilidad, no pronostico).

Convencion temporal de cada anio t:

1. Al INICIO vence el principal con `vence == t`. Con la caja y la nueva emision se paga,
   en este orden: principal, pasivo contingente y deficit primario.
2. La nueva emision paga desde ese anio `referencia_t + spread_t`.
3. Al CIERRE se pagan los intereses de todo lo vigente durante el anio.

Importes en millones de USD, tasas en % anual, spreads en puntos basicos.
Los cupones antiguos no cambian cuando sube el rendimiento exigido hoy.
Los estados son ficticios y ningun supuesto es un pronostico.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from math import isfinite

from .deuda import crecimiento_nominal

MODOS_INTERES = ("aparte", "caja", "emision", "capitalizar")
TOLERANCIA = 1e-6


def tasa_nueva(referencia_pct: float, spread_pb: float) -> float:
    """100 puntos basicos = 1 punto porcentual."""
    return referencia_pct + spread_pb / 100


@dataclass(frozen=True)
class Instrumento:
    nombre: str
    principal: float
    emision: int
    vence: int
    cupon_pct: float            # fijo; si es variable, margen sobre la referencia
    variable: bool = False
    moneda: str = "USD"
    clase: str = "bono"         # bono | mora | atraso

    def __post_init__(self) -> None:
        if self.moneda != "USD":
            raise ValueError("el motor solo admite USD: convierte antes y declara el tipo de cambio")
        if not isfinite(self.principal) or self.principal < 0 or not isfinite(self.cupon_pct):
            raise ValueError("principal y cupon deben ser finitos y el principal no negativo")
        if self.vence <= self.emision:
            raise ValueError("el vencimiento debe ser posterior a la emision")

    def tasa(self, referencia_pct: float) -> float:
        return referencia_pct + self.cupon_pct if self.variable else self.cupon_pct


def cartera(total: float, fraccion_anual: float, cupon_pct: float = 4.0) -> list[Instrumento]:
    """Cohortes: cada anio vence `fraccion_anual` del total inicial hasta agotarlo."""
    if not 0 < fraccion_anual <= 1:
        raise ValueError("la fraccion que vence va de 0 (excluido) a 1")
    salida, resto, anio = [], total, 1
    while resto > TOLERANCIA:
        monto = min(resto, total * fraccion_anual)
        salida.append(Instrumento(f"inicial-{anio}", monto, 0, anio, cupon_pct))
        resto -= monto
        anio += 1
    return salida


@dataclass(frozen=True)
class Supuesto:
    """Hipotesis de un anio. `acceso` es la fraccion de la emision pedida que el mercado compra."""

    referencia_pct: float = 4.0
    spread_pb: float = 200.0
    acceso: float = 1.0
    balance_primario: float = 0.0       # millones; negativo es deficit
    crecimiento_real_pct: float = 2.0
    inflacion_pct: float = 0.0
    contingente: float = 0.0            # pasivo contingente que se materializa
    perdida_activos: float = 0.0        # caja que desaparece

    def __post_init__(self) -> None:
        if not all(isfinite(v) for v in self.__dict__.values()):
            raise ValueError("falta un supuesto o no es finito")
        if not 0 <= self.acceso <= 1:
            raise ValueError("el acceso al mercado va de 0 a 1")
        if self.contingente < 0 or self.perdida_activos < 0:
            raise ValueError("contingentes y perdidas no pueden ser negativos")


@dataclass(frozen=True)
class Retroalimentacion:
    """Regla SUPUESTA que suma spread segun el cierre anterior. No es una estimacion."""

    pb_por_punto_deuda: float = 0.0
    deuda_referencia_pct: float = 60.0
    pb_por_punto_contraccion: float = 0.0

    def adicional(self, deuda_pib_previa: float, crecimiento_previo: float | None) -> float:
        extra = self.pb_por_punto_deuda * max(0.0, deuda_pib_previa - self.deuda_referencia_pct)
        if crecimiento_previo is not None:
            extra += self.pb_por_punto_contraccion * max(0.0, -crecimiento_previo)
        return extra


@dataclass(frozen=True)
class Reestructuracion:
    anio: int
    quita: float                # fraccion del principal que se condona
    plazo: int
    cupon_pct: float

    def __post_init__(self) -> None:
        if not 0 <= self.quita <= 1 or self.plazo < 1 or self.anio < 1:
            raise ValueError("reestructuracion fuera de dominio")


@dataclass(frozen=True)
class Fila:
    anio: int
    spread_pb: float
    referencia_pct: float
    tasa_nueva_pct: float
    deuda_inicial: float
    vence: float
    renovado: float             # principal vencido pagado con emision nueva
    emision: float              # toda la emision colocada en el anio
    emision_pedida: float
    interes: float
    interes_pagado: float
    capitalizado: float
    necesidad_bruta: float      # vencimientos + deficit + contingente + intereses
    faltante: float             # lo que no se pudo pagar
    quita: float
    deuda_final: float
    pib: float
    deuda_pib_pct: float
    caja: float
    estado: str
    principal_pagado: float
    gasto_impago: float         # contingente, deficit o interes que pasa a ser deuda


def _pib(pib: float, s: Supuesto) -> float:
    if s.crecimiento_real_pct <= -100 or s.inflacion_pct <= -100:
        raise ValueError("el PIB nominal llega a cero o menos: deuda/PIB no esta definida")
    nuevo = pib * (1 + crecimiento_nominal(s.crecimiento_real_pct, s.inflacion_pct) / 100)
    if nuevo <= TOLERANCIA:
        raise ValueError("el PIB nominal llega a cero o menos: deuda/PIB no esta definida")
    return nuevo


def simular(instrumentos: list[Instrumento], supuestos: list[Supuesto], pib_inicial: float,
            *, plazo_nuevo: int = 1, intereses: str = "aparte", caja_inicial: float = 0.0,
            spread_maximo_pb: float | None = None, regla: Retroalimentacion | None = None,
            reestructuracion: Reestructuracion | None = None) -> list[Fila]:
    if intereses not in MODOS_INTERES:
        raise ValueError(f"modo de intereses desconocido: {intereses}")
    if not isfinite(pib_inicial) or pib_inicial <= 0:
        raise ValueError("el PIB inicial debe ser positivo")
    if plazo_nuevo < 1 or caja_inicial < 0:
        raise ValueError("plazo y caja fuera de dominio")
    if any(i.vence < 1 for i in instrumentos):
        raise ValueError("hay instrumentos que ya vencieron antes del anio 1")

    vivos = list(instrumentos)
    pib, caja, crecimiento_previo, en_impago = pib_inicial, caja_inicial, None, False
    filas: list[Fila] = []
    for t, s in enumerate(supuestos, start=1):
        deuda_inicial = sum(i.principal for i in vivos)
        spread = s.spread_pb
        if regla:
            # solo informacion del cierre anterior
            spread += regla.adicional(100 * deuda_inicial / pib, crecimiento_previo)
        tasa = tasa_nueva(s.referencia_pct, spread)

        quita, reestructura = 0.0, bool(reestructuracion and reestructuracion.anio == t)
        if reestructura:
            quita = deuda_inicial * reestructuracion.quita
            vivos = [Instrumento("reestructurado", deuda_inicial - quita, t - 1,
                                 t + reestructuracion.plazo, reestructuracion.cupon_pct)]
            en_impago = False

        cerrado = en_impago or (spread_maximo_pb is not None and spread > spread_maximo_pb)
        acceso = 0.0 if cerrado else s.acceso

        vencidos = [i for i in vivos if i.vence <= t]
        vivos = [i for i in vivos if i.vence > t]
        vence = sum(i.principal for i in vencidos)
        deficit = max(0.0, -s.balance_primario)
        caja = max(0.0, caja - s.perdida_activos)

        obligaciones = vence + s.contingente + deficit
        pedida = max(0.0, obligaciones - caja)
        emitido = pedida * acceso
        fondos = caja + emitido

        pagado_principal = min(vence, fondos)
        fondos -= pagado_principal
        pagado_contingente = min(s.contingente, fondos)
        fondos -= pagado_contingente
        pagado_deficit = min(deficit, fondos)
        caja = fondos - pagado_deficit
        if emitido > TOLERANCIA:
            vivos.append(Instrumento(f"emision-{t}", emitido, t - 1, t + plazo_nuevo, tasa))

        mora = vence - pagado_principal
        atraso = (s.contingente - pagado_contingente) + (deficit - pagado_deficit)

        interes = sum(i.principal * i.tasa(s.referencia_pct) / 100 for i in vivos)
        # el principal en mora devenga su cupon mientras no se paga
        interes += sum(i.principal * i.tasa(s.referencia_pct) / 100 for i in vencidos) * (
            mora / vence if vence else 0.0)

        caja += max(0.0, s.balance_primario)
        capitalizado, emitido_interes, pedido_interes, interes_pagado = 0.0, 0.0, 0.0, 0.0
        if intereses == "aparte":
            interes_pagado = interes
        elif intereses == "capitalizar":
            capitalizado = interes
        else:
            interes_pagado = min(interes, caja)
            caja -= interes_pagado
            if intereses == "emision":
                pedido_interes = interes - interes_pagado
                emitido_interes = pedido_interes * acceso
                interes_pagado += emitido_interes
        interes_impago = max(0.0, interes - interes_pagado - capitalizado)

        # nada impagado desaparece: queda como deuda exigible el anio siguiente
        if mora > TOLERANCIA:
            cupon = sum(i.principal * i.tasa(s.referencia_pct) for i in vencidos) / vence
            vivos.append(Instrumento("mora", mora, t - 1, t + 1, cupon, clase="mora"))
        if atraso + interes_impago > TOLERANCIA:
            vivos.append(Instrumento("atraso", atraso + interes_impago, t - 1, t + 1, 0.0,
                                     clase="atraso"))
        if capitalizado > TOLERANCIA:
            vivos.append(Instrumento("capitalizado", capitalizado, t, t + plazo_nuevo, tasa))
        if emitido_interes > TOLERANCIA:
            vivos.append(Instrumento("emision-interes", emitido_interes, t, t + plazo_nuevo, tasa))

        faltante = mora + atraso + interes_impago
        if faltante > TOLERANCIA:
            en_impago = True
            estado = "impago" if mora + interes_impago > TOLERANCIA else "atraso de gasto"
        elif reestructura:
            estado = "reestructurado"
        elif pedida + pedido_interes <= TOLERANCIA:
            estado = "sin emision necesaria"
        elif acceso >= 1 - TOLERANCIA:
            estado = "emision completa"
        else:
            estado = "emision parcial, cubierto con caja"

        pib = _pib(pib, s)
        deuda_final = sum(i.principal for i in vivos)
        filas.append(Fila(
            t, spread, s.referencia_pct, tasa, deuda_inicial, vence,
            min(emitido, pagado_principal), emitido + emitido_interes, pedida + pedido_interes,
            interes, interes_pagado, capitalizado, obligaciones + interes, faltante, quita,
            deuda_final, pib, 100 * deuda_final / pib, caja, estado,
            pagado_principal, atraso + interes_impago))
        crecimiento_previo = s.crecimiento_real_pct
    return filas


def primer_anio_inviable(filas: list[Fila]) -> int | None:
    """Primer anio en que algo exigible queda sin pagar."""
    return next((f.anio for f in filas if f.faltante > TOLERANCIA), None)


# --- Escenarios pedagogicos: TODOS son hipotesis -----------------------------------------

DEUDA = 6_000.0
PIB = 10_000.0
SPREADS = (200.0, 400.0, 600.0, 800.0)


def trayectoria(spreads=SPREADS, **cambios) -> list[Supuesto]:
    base = Supuesto(**cambios)
    return [replace(base, spread_pb=s) for s in spreads]


def casos() -> list[tuple[str, list[Fila]]]:
    todo = cartera(DEUDA, 1.0)

    def correr(supuestos=None, instrumentos=todo, **kw) -> list[Fila]:
        kw.setdefault("plazo_nuevo", 1)
        return simular(instrumentos, supuestos or trayectoria(), PIB, **kw)

    largos = {"plazo_nuevo": 10}
    return [
        ("referencia: renueva 100 %, intereses aparte", correr()),
        ("intereses con nueva deuda", correr(intereses="emision")),
        ("intereses capitalizados", correr(intereses="capitalizar")),
        ("crecimiento -2 %", correr(trayectoria(crecimiento_real_pct=-2))),
        ("crecimiento -5 %", correr(trayectoria(crecimiento_real_pct=-5))),
        ("crecimiento -10 %", correr(trayectoria(crecimiento_real_pct=-10))),
        ("spread decreciente", correr(trayectoria(SPREADS[::-1]))),
        ("vence 20 % al anio", correr(instrumentos=cartera(DEUDA, 0.2), **largos)),
        ("vence 40 % al anio", correr(instrumentos=cartera(DEUDA, 0.4), **largos)),
        ("vence 60 % al anio", correr(instrumentos=cartera(DEUDA, 0.6), **largos)),
        ("mercado compra el 70 %, caja 2 000", correr(trayectoria(acceso=0.7),
                                                      caja_inicial=2_000)),
        ("mercado cerrado", correr(trayectoria(acceso=0.0))),
        ("cierra sobre 500 pb", correr(spread_maximo_pb=500)),
        ("deficit primario de 300", correr(trayectoria(balance_primario=-300))),
        ("pasivo contingente de 500 al anio", correr(trayectoria(contingente=500))),
        ("perdida de caja e ingresos insuficientes",
         correr(trayectoria(perdida_activos=1_000, balance_primario=-100, acceso=0.9),
                caja_inicial=1_500, intereses="caja")),
        ("cierre y reestructuracion en el anio 3", correr(
            trayectoria(), spread_maximo_pb=500,
            reestructuracion=Reestructuracion(anio=3, quita=0.30, plazo=10, cupon_pct=5.0))),
    ]


def tabla(filas: list[Fila]) -> str:
    cabecera = ("| Anio | Spread pb | Ref. % | Tasa nueva % | Vence | Renovado | Interes "
                "| Necesidad | Faltante | Deuda final | PIB | Deuda/PIB % | Caja | Estado |\n"
                "|" + "---:|" * 13 + "---|\n")
    return cabecera + "\n".join(
        f"| {f.anio} | {f.spread_pb:.0f} | {f.referencia_pct:.1f} | {f.tasa_nueva_pct:.2f} "
        f"| {f.vence:,.0f} | {f.renovado:,.0f} | {f.interes:,.1f} | {f.necesidad_bruta:,.0f} "
        f"| {f.faltante:,.0f} | {f.deuda_final:,.0f} | {f.pib:,.0f} | {f.deuda_pib_pct:.1f} "
        f"| {f.caja:,.0f} | {f.estado} |" for f in filas)


def informe(filas: list[Fila], titulo: str, comparar: bool = True) -> str:
    quiebre = primer_anio_inviable(filas)
    partes = [
        f"# Refinanciamiento soberano (ficticio): {titulo}",
        "> Spreads, tasas, acceso y crecimiento son un **escenario supuesto**. Intereses,\n"
        "> deuda y caja son **resultado contable** de esos supuestos. No hay ninguna\n"
        "> **prediccion calibrada**: no se uso ningun dato de un pais real.",
        "## 1. Tabla anual (millones de USD)\n\n" + tabla(filas),
        "## 2. Lectura\n\n"
        f"- Intereses acumulados: {sum(f.interes for f in filas):,.1f}.\n"
        f"- Deuda final: {filas[-1].deuda_final:,.0f} ({filas[-1].deuda_pib_pct:.1f} % del PIB).\n"
        + (f"- El refinanciamiento deja de ser viable en el anio {quiebre}: queda un pago "
           "sin cubrir." if quiebre else
           "- No queda ningun pago sin cubrir en el horizonte. No prueba que sea sostenible."),
    ]
    if comparar:
        partes.append(
            "## 3. Casos de comparacion\n\n| Caso | Intereses acumulados | Deuda final "
            "| Deuda/PIB % | Primer impago o atraso |\n|---|---:|---:|---:|---|\n"
            + "\n".join(
                f"| {n} | {sum(f.interes for f in c):,.0f} | {c[-1].deuda_final:,.0f} "
                f"| {c[-1].deuda_pib_pct:.1f} | {primer_anio_inviable(c) or 'ninguno'} |"
                for n, c in casos()))
    partes.append(
        "## 4. Riesgos y limites\n\n"
        "- Paso anual: una crisis de liquidez puede ocurrir dentro del anio.\n"
        "- Solo USD; sin riesgo cambiario, plazos intermedios ni curva de rendimientos.\n"
        "- El acceso al mercado es un supuesto, no una funcion estimada.\n"
        "- Tras un impago el mercado queda cerrado hasta una reestructuracion explicita.\n"
        "- La reestructuracion no modela negociacion, litigios ni efectos sobre el PIB.\n"
        "- Sin intereses por mora adicionales ni sobre los atrasos.")
    return "\n\n".join(p.rstrip() for p in partes) + "\n"
