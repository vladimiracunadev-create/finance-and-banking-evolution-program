"""Interfaz de linea de comandos del laboratorio de riesgo macrofinanciero.

Uso:
    python apps/macrofinancial_risk_lab/cli.py merton --capital 12 --vol 0.4 --deuda 100
    python apps/macrofinancial_risk_lab/cli.py escenarios
    python apps/macrofinancial_risk_lab/cli.py panel
    python apps/macrofinancial_risk_lab/cli.py informe --salida informe.md
    python apps/macrofinancial_risk_lab/cli.py datos
    python apps/macrofinancial_risk_lab/cli.py dar --salida dar.md
    python apps/macrofinancial_risk_lab/cli.py deuda --deuda 60 --tasa 6 --crecimiento 2 --inflacion 3 --primario 0.5
    python apps/macrofinancial_risk_lab/cli.py refinanciar --deuda 6000 --spreads 200,400,600,800
    python apps/macrofinancial_risk_lab/cli.py spread
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from apps.macrofinancial_risk_lab import (  # noqa: E402
    analisis, dar, datos, deuda, escenarios, informe, merton, refinanciamiento, spread,
)


def lista(texto: str) -> list[float]:
    return [float(v) for v in texto.split(",")]


def _serie(valores: list[float], anios: int, nombre: str) -> list[float]:
    """Un valor vale para todos los anios; varios deben ser exactamente uno por anio."""
    if len(valores) == 1:
        return valores * anios
    if len(valores) != anios:
        raise SystemExit(f"{nombre}: se esperaban 1 o {anios} valores")
    return valores


def _argumentos_refinanciar(sub) -> None:
    f = sub.add_parser("refinanciar", help="importes en millones de USD salvo --unidad usd")
    f.add_argument("--deuda", type=float, default=refinanciamiento.DEUDA)
    f.add_argument("--pib", type=float, default=refinanciamiento.PIB)
    f.add_argument("--unidad", choices=("musd", "usd"), default="musd")
    f.add_argument("--spreads", type=lista, default=list(refinanciamiento.SPREADS),
                   help="puntos basicos, uno por anio")
    for nombre, defecto, ayuda in (
            ("referencia", "4", "%% anual"), ("acceso", "100", "%% que compra el mercado"),
            ("crecimiento", "2", "%% real"), ("inflacion", "0", "%%"),
            ("balance", "0", "balance primario; negativo es deficit"),
            ("contingente", "0", "pasivo que se materializa"), ("perdida", "0", "caja perdida")):
        f.add_argument(f"--{nombre}", type=lista, default=lista(defecto), help=ayuda)
    f.add_argument("--vence", type=float, default=100.0, help="%% de la deuda inicial cada anio")
    f.add_argument("--plazo", type=int, default=1, help="anios de la emision nueva")
    f.add_argument("--cupon", type=float, default=4.0, help="cupon %% de la deuda antigua")
    f.add_argument("--intereses", choices=refinanciamiento.MODOS_INTERES, default="aparte")
    f.add_argument("--caja", type=float, default=0.0)
    f.add_argument("--spread-maximo", type=float)
    f.add_argument("--pb-por-deuda", type=float, default=0.0)
    f.add_argument("--pb-por-contraccion", type=float, default=0.0)
    f.add_argument("--reestructurar", type=lista, help="anio,quita %%,plazo,cupon %%")
    f.add_argument("--sin-comparar", action="store_true")
    f.add_argument("--salida", type=Path)


def _refinanciar(a) -> str:
    m = refinanciamiento
    escala = 1e-6 if a.unidad == "usd" else 1.0
    n = len(a.spreads)
    s = {k: _serie(getattr(a, k), n, k) for k in (
        "referencia", "acceso", "crecimiento", "inflacion", "balance", "contingente", "perdida")}
    supuestos = [m.Supuesto(
        s["referencia"][t], a.spreads[t], s["acceso"][t] / 100, s["balance"][t] * escala,
        s["crecimiento"][t], s["inflacion"][t], s["contingente"][t] * escala,
        s["perdida"][t] * escala) for t in range(n)]
    regla = None
    if a.pb_por_deuda or a.pb_por_contraccion:
        regla = m.Retroalimentacion(a.pb_por_deuda, 60.0, a.pb_por_contraccion)
    acuerdo = None
    if a.reestructurar:
        anio, quita, plazo, cupon = a.reestructurar
        acuerdo = m.Reestructuracion(int(anio), quita / 100, int(plazo), cupon)
    filas = m.simular(
        m.cartera(a.deuda * escala, a.vence / 100, a.cupon), supuestos, a.pib * escala,
        plazo_nuevo=a.plazo, intereses=a.intereses, caja_inicial=a.caja * escala,
        spread_maximo_pb=a.spread_maximo, regla=regla, reestructuracion=acuerdo)
    return m.informe(filas, "escenario del usuario", comparar=not a.sin_comparar)


def _entregar(texto: str, salida: Path | None) -> None:
    if salida:
        salida.write_text(texto, encoding="utf-8", newline=chr(10))
        print(f"escrito {salida}")
    else:
        print(texto)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Laboratorio educativo con datos sinteticos")
    sub = parser.add_subparsers(dest="orden", required=True)
    m = sub.add_parser("merton")
    m.add_argument("--capital", type=float, required=True)
    m.add_argument("--vol", type=float, required=True)
    m.add_argument("--deuda", type=float, required=True)
    m.add_argument("--tasa", type=float, default=0.04)
    sub.add_parser("escenarios")
    sub.add_parser("panel")
    i = sub.add_parser("informe")
    i.add_argument("--salida", type=Path)
    sub.add_parser("datos")
    r = sub.add_parser("dar")
    r.add_argument("--salida", type=Path)
    d = sub.add_parser("deuda")
    d.add_argument("--deuda", type=float, required=True)
    d.add_argument("--tasa", type=float, required=True)
    d.add_argument("--crecimiento", type=float, required=True)
    d.add_argument("--inflacion", type=float, required=True)
    d.add_argument("--primario", type=float, required=True)
    d.add_argument("--ajuste", type=float, default=0.0)
    _argumentos_refinanciar(sub)
    sub.add_parser("spread")
    args = parser.parse_args(argv)

    if args.orden == "merton":
        e = merton.resolver(args.capital, args.vol, args.deuda, args.tasa)
        print(f"activos implicitos   {e.activos:12.3f}")
        print(f"volatilidad activos  {e.volatilidad_activos:12.2%}")
        print(f"distancia (d2)       {e.distancia:12.3f}")
        print(f"PD neutral al riesgo {e.probabilidad:12.4%}")
    elif args.orden == "datos":
        print(f"escrito {datos.escribir()}")
        print(f"escrito {deuda.escribir()}")
    elif args.orden == "refinanciar":
        try:
            _entregar(_refinanciar(args), args.salida)
        except ValueError as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
    elif args.orden == "spread":
        v = spread.validar(datos.cargar())
        print("modelo sintetico educativo, NO calibrado")
        print(f"pronosticos fuera de muestra  {v['pronosticos']}")
        print(f"error medio del modelo        {v['error_modelo_pb']:7.1f} pb")
        print(f"error medio de 'sin cambio'   {v['error_sin_cambio_pb']:7.1f} pb")
    elif args.orden == "deuda":
        base = (args.deuda, args.tasa, args.crecimiento, args.inflacion)
        nueva = deuda.siguiente(*base, args.primario, args.ajuste)
        print(f"deuda/PIB al cierre   {nueva:8.2f}")
        print(f"cambio                {nueva - args.deuda:+8.2f}")
        print(f"primario estabilizador {deuda.balance_que_estabiliza(*base, args.ajuste):7.2f}")
    elif args.orden == "dar":
        texto = dar.informe(deuda.cargar())
        if args.salida:
            args.salida.write_text(texto, encoding="utf-8", newline=chr(10))
            print(f"escrito {args.salida}")
        else:
            print(texto)
    else:
        filas = datos.cargar()
        if args.orden == "escenarios":
            for e in escenarios.evaluar(analisis.estimar(filas)):
                print(f"{e.escenario.nombre:<8} GaR {e.gar5:6.2f} %  spread +{e.spread_cambio_pb:5.0f} pb  "
                      f"sistema99 {e.sistema.cuantil:6.2%}  CET1 {e.cet1:6.2%}")
        elif args.orden == "panel":
            a = analisis.estimar(filas).ajuste
            for n in a.nombres:
                print(f"{n:<14} {a.coef(n):9.3f}  (ee {a.error(n):6.3f})")
        else:
            texto = informe.generar(filas)
            if args.salida:
                args.salida.write_text(texto, encoding="utf-8", newline="\n")
                print(f"escrito {args.salida}")
            else:
                print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
