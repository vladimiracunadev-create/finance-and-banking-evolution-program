"""Interfaz de linea de comandos del laboratorio de riesgo macrofinanciero.

Uso:
    python apps/macrofinancial_risk_lab/cli.py merton --capital 12 --vol 0.4 --deuda 100
    python apps/macrofinancial_risk_lab/cli.py escenarios
    python apps/macrofinancial_risk_lab/cli.py panel
    python apps/macrofinancial_risk_lab/cli.py informe --salida informe.md
    python apps/macrofinancial_risk_lab/cli.py datos
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from apps.macrofinancial_risk_lab import analisis, datos, escenarios, informe, merton  # noqa: E402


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
    args = parser.parse_args(argv)

    if args.orden == "merton":
        e = merton.resolver(args.capital, args.vol, args.deuda, args.tasa)
        print(f"activos implicitos   {e.activos:12.3f}")
        print(f"volatilidad activos  {e.volatilidad_activos:12.2%}")
        print(f"distancia (d2)       {e.distancia:12.3f}")
        print(f"PD neutral al riesgo {e.probabilidad:12.4%}")
    elif args.orden == "datos":
        print(f"escrito {datos.escribir()}")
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
