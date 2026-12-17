"""Core of ARA 1274 Recruitment Simulator.

Illustrative scenario maths with the user's own assumptions:
  applicants      = openings * applicants_per_opening
  expected_hires  = min(openings, applicants * conversion_pct / 100)
  total_cost      = expected_hires * cost_per_hire
                    + recruiter_hours * recruiter_hourly_cost
  estimated_days  = days / fill_rate   (time to fill every opening
                    if the pipeline keeps converting at that rate)
It is a what-if model, not a forecast and not financial advice.
"""
import math
from xml.sax.saxutils import escape

DATE = "2026-12-17"
DEFAULT_HOURLY = 75.0

FIELDS = ("openings", "applicants_per_opening", "conversion_pct",
          "cost_per_hire", "recruiter_hours", "days")


def _num(s, key, lo, hi):
    try:
        v = float(s[key])
    except (KeyError, TypeError, ValueError):
        raise ValueError(f"missing or invalid field: {key}")
    if not math.isfinite(v) or not (lo <= v <= hi):
        raise ValueError(f"{key} out of range [{lo}, {hi}]: {v}")
    return v


def validate(s):
    if not isinstance(s, dict):
        raise ValueError("scenario must be an object")
    if not str(s.get("name", "")).strip():
        raise ValueError("scenario without name")
    _num(s, "openings", 1, 100000)
    _num(s, "applicants_per_opening", 0, 100000)
    _num(s, "conversion_pct", 0, 100)
    _num(s, "cost_per_hire", 0, 10_000_000)
    _num(s, "recruiter_hours", 0, 1_000_000)
    _num(s, "days", 1, 3650)
    if "recruiter_hourly_cost" in s:
        _num(s, "recruiter_hourly_cost", 0, 100000)


def simulate_one(s):
    """Simulate a single hiring scenario. Pure and deterministic."""
    validate(s)
    openings = float(s["openings"])
    apo = float(s["applicants_per_opening"])
    conv = float(s["conversion_pct"])
    cph = float(s["cost_per_hire"])
    hours = float(s["recruiter_hours"])
    days = float(s["days"])
    hourly = float(s.get("recruiter_hourly_cost", DEFAULT_HOURLY))

    applicants = openings * apo
    raw_hires = applicants * conv / 100.0
    expected = min(openings, raw_hires)
    fill = expected / openings if openings else 0.0
    total_cost = expected * cph + hours * hourly
    est_days = days / fill if fill > 0 else None
    needed = math.ceil(openings / (conv / 100.0)) if conv > 0 else None
    return {
        "name": str(s["name"]),
        "openings": openings, "applicants_per_opening": apo,
        "conversion_pct": conv, "cost_per_hire": cph,
        "recruiter_hours": hours, "recruiter_hourly_cost": hourly,
        "days": days,
        "applicants": round(applicants, 2),
        "expected_hires": round(expected, 2),
        "fill_rate_pct": round(fill * 100, 2),
        "shortfall": round(openings - expected, 2),
        "applicants_needed": needed,
        "total_cost": round(total_cost, 2),
        "cost_per_expected_hire": round(total_cost / expected, 2) if expected else None,
        "cost_per_applicant": round(total_cost / applicants, 2) if applicants else None,
        "hours_per_hire": round(hours / expected, 2) if expected else None,
        "estimated_days_to_fill": round(est_days, 1) if est_days is not None else None,
        "fills_all_openings": expected >= openings,
    }


def simulate(scenarios):
    """Simulate and compare scenarios; rank by cost per expected hire."""
    if not scenarios:
        raise ValueError("no scenarios")
    results = [simulate_one(s) for s in scenarios]
    priced = [r for r in results if r["cost_per_expected_hire"] is not None]
    timed = [r for r in results if r["estimated_days_to_fill"] is not None]
    cheapest = min(priced, key=lambda r: r["cost_per_expected_hire"])["name"] if priced else None
    fastest = min(timed, key=lambda r: r["estimated_days_to_fill"])["name"] if timed else None
    best_fill = max(results, key=lambda r: r["fill_rate_pct"])["name"]
    return {
        "agent": "ara1274", "date": DATE, "count": len(results),
        "scenarios": results,
        "comparison": {"cheapest_per_hire": cheapest, "fastest_to_fill": fastest,
                       "best_fill_rate": best_fill},
        "assumptions": {
            "expected_hires": "min(openings, openings*applicants_per_opening*conversion_pct/100)",
            "total_cost": "expected_hires*cost_per_hire + recruiter_hours*recruiter_hourly_cost",
            "estimated_days_to_fill": "days / fill_rate",
            "default_recruiter_hourly_cost": DEFAULT_HOURLY,
        },
    }


def demo_scenarios():
    """Fixed fictional demo data (reference date 2026-12-17)."""
    return [
        {"name": "Steady pipeline", "openings": 12, "applicants_per_opening": 18,
         "conversion_pct": 4.0, "cost_per_hire": 3200, "recruiter_hours": 240, "days": 60},
        {"name": "Referral push", "openings": 12, "applicants_per_opening": 10,
         "conversion_pct": 9.0, "cost_per_hire": 1800, "recruiter_hours": 180, "days": 45},
        {"name": "Agency sprint", "openings": 12, "applicants_per_opening": 30,
         "conversion_pct": 3.0, "cost_per_hire": 6500, "recruiter_hours": 90, "days": 30},
    ]


def chart_svg(scenarios):
    """Deterministic bar chart: total cost per scenario, fill rate labels."""
    sim = simulate(scenarios)
    rows = sim["scenarios"]
    max_cost = max((r["total_cost"] for r in rows), default=0) or 1
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Recruitment scenario costs">',
           '<rect width="880" height="460" fill="#171204"/>',
           '<text x="40" y="48" font-family="monospace" font-size="24" font-weight="700" fill="#fef9c3">ARA 1274 — Scenario total cost</text>',
           '<text x="40" y="76" font-family="monospace" font-size="14" fill="#d6c48a">Illustrative simulation with your own assumptions · 2026-12-17</text>']
    colors = ["#eab308", "#f59e0b", "#facc15", "#ca8a04", "#fde047"]
    for i, r in enumerate(rows):
        y = 120 + i * 100
        w = r["total_cost"] / max_cost * 560
        out.append(f'<text x="40" y="{y}" font-family="monospace" font-size="16" fill="#fef3c7">{escape(r["name"])}</text>')
        out.append(f'<rect x="40" y="{y + 12}" width="{w:.1f}" height="34" rx="10" fill="{colors[i % len(colors)]}"/>')
        out.append(f'<text x="{52 + w:.1f}" y="{y + 35}" font-family="monospace" font-size="15" fill="#fef9c3">{r["total_cost"]:.0f}</text>')
        out.append(f'<text x="40" y="{y + 68}" font-family="monospace" font-size="13" fill="#d6c48a">'
                   f'expected hires {r["expected_hires"]:.1f}/{r["openings"]:.0f} · fill {r["fill_rate_pct"]:.0f}% · '
                   f'per hire {r["cost_per_expected_hire"] if r["cost_per_expected_hire"] is not None else "-"} · '
                   f'est. {r["estimated_days_to_fill"] if r["estimated_days_to_fill"] is not None else "-"} days</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
