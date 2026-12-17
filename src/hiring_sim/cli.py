import argparse, json, sys
from .core import chart_svg, demo_scenarios, simulate
from .server import serve

TITLES={"en":"ARA 1274 — Recruitment Simulator (demo, 2026-12-17)",
        "pt":"ARA 1274 — Simulador de Recrutamento (demo, 2026-12-17)",
        "es":"ARA 1274 — Simulador de Reclutamiento (demo, 2026-12-17)"}
LABELS={
 "en":("expected hires","fill","total cost","per hire","est. days","cheapest per hire","fastest to fill","best fill"),
 "pt":("contratações esperadas","preenchimento","custo total","por contratação","dias estimados","mais barato por contratação","mais rápido","melhor preenchimento"),
 "es":("contrataciones esperadas","cobertura","costo total","por contratación","días estimados","más barato por contratación","más rápido","mejor cobertura")}

def show(sim, lang="en"):
    print(TITLES.get(lang,TITLES["en"]))
    lb=LABELS.get(lang,LABELS["en"])
    for r in sim["scenarios"]:
        print(f"- {r['name']:<18} {lb[0]} {r['expected_hires']:.1f}/{r['openings']:.0f} · {lb[1]} {r['fill_rate_pct']:.0f}% · "
              f"{lb[2]} {r['total_cost']:.0f} · {lb[3]} {r['cost_per_expected_hire']} · {lb[4]} {r['estimated_days_to_fill']}")
    c=sim["comparison"]
    print(f"{lb[5]}: {c['cheapest_per_hire']} · {lb[6]}: {c['fastest_to_fill']} · {lb[7]}: {c['best_fill_rate']}")

def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version","version"):
        print("ara1274 1.0.0"); return 0
    ap=argparse.ArgumentParser(prog="ara1274")
    ap.add_argument("cmd",nargs="?",default="demo",choices=["demo","simulate","grafico","serve"])
    ap.add_argument("arg",nargs="?")
    ap.add_argument("--lang",default="en",choices=["en","pt","es"])
    a=ap.parse_args(argv)
    if a.cmd=="demo":
        show(simulate(demo_scenarios()),a.lang); return 0
    if a.cmd=="simulate":
        if not a.arg:
            print("usage: ara1274 simulate exemplo/scenarios.json",file=sys.stderr); return 2
        with open(a.arg,encoding="utf-8") as f: data=json.load(f)
        show(simulate(data["scenarios"]),a.lang); return 0
    if a.cmd=="grafico":
        out=a.arg or "assets/grafico.svg"
        with open(out,"w",encoding="utf-8") as f: f.write(chart_svg(demo_scenarios()))
        print("wrote",out); return 0
    if a.cmd=="serve":
        serve(); return 0
    return 2
