import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from hiring_sim.core import chart_svg, demo_scenarios, simulate, simulate_one
from hiring_sim.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

def i18n_keys():
    """Extract the key set of each language dict from the page."""
    out = {}
    for lang in ("en", "pt", "es"):
        m = re.search(r"\n" + lang + r":\{(.*?)\}", PAGE, re.S)
        assert m, lang
        out[lang] = set(re.findall(r"([A-Za-z]+):\"", m.group(1)))
    return out

class TestHiring(unittest.TestCase):
    def test_demo(self):
        s = simulate(demo_scenarios())
        self.assertEqual(s["count"], 3)
        self.assertEqual(s["date"], "2026-12-17")
        r = s["scenarios"][0]
        self.assertEqual(r["applicants"], 216)
        self.assertEqual(r["expected_hires"], 8.64)
        self.assertEqual(r["fill_rate_pct"], 72.0)
        self.assertEqual(r["total_cost"], 45648.0)
        self.assertEqual(r["cost_per_expected_hire"], 5283.33)
        self.assertEqual(r["estimated_days_to_fill"], 83.3)
        self.assertEqual(s["comparison"]["cheapest_per_hire"], "Referral push")
        self.assertEqual(s["comparison"]["fastest_to_fill"], "Agency sprint")

    def test_cap_at_openings_and_needed(self):
        r = simulate_one({"name": "x", "openings": 5, "applicants_per_opening": 100,
                          "conversion_pct": 50, "cost_per_hire": 100,
                          "recruiter_hours": 10, "days": 30})
        self.assertEqual(r["expected_hires"], 5)
        self.assertTrue(r["fills_all_openings"])
        self.assertEqual(r["applicants_needed"], 10)
        self.assertEqual(r["estimated_days_to_fill"], 30.0)
        self.assertEqual(r["total_cost"], 5 * 100 + 10 * 75)

    def test_zero_conversion(self):
        r = simulate_one({"name": "x", "openings": 5, "applicants_per_opening": 10,
                          "conversion_pct": 0, "cost_per_hire": 100,
                          "recruiter_hours": 0, "days": 30})
        self.assertEqual(r["expected_hires"], 0)
        self.assertIsNone(r["cost_per_expected_hire"])
        self.assertIsNone(r["estimated_days_to_fill"])
        self.assertIsNone(r["applicants_needed"])
        self.assertEqual(r["shortfall"], 5)

    def test_custom_hourly(self):
        base = {"name": "x", "openings": 2, "applicants_per_opening": 10,
                "conversion_pct": 10, "cost_per_hire": 0,
                "recruiter_hours": 10, "days": 10}
        self.assertEqual(simulate_one(base)["total_cost"], 750)
        self.assertEqual(simulate_one(dict(base, recruiter_hourly_cost=100))["total_cost"], 1000)

    def test_errors(self):
        with self.assertRaises(ValueError):
            simulate([])
        with self.assertRaises(ValueError):
            simulate_one({"name": "x", "openings": 0, "applicants_per_opening": 1,
                          "conversion_pct": 1, "cost_per_hire": 1,
                          "recruiter_hours": 1, "days": 1})
        with self.assertRaises(ValueError):
            simulate_one({"openings": 1, "applicants_per_opening": 1,
                          "conversion_pct": 1, "cost_per_hire": 1,
                          "recruiter_hours": 1, "days": 1})
        with self.assertRaises(ValueError):
            simulate_one({"name": "x", "openings": 1, "applicants_per_opening": 1,
                          "conversion_pct": 101, "cost_per_hire": 1,
                          "recruiter_hours": 1, "days": 1})

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_scenarios()), chart_svg(demo_scenarios()))
        self.assertIn("Referral push", chart_svg(demo_scenarios()))

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1274-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       'type="range"', "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)
        keys = i18n_keys()
        self.assertEqual(keys["en"], keys["pt"])
        self.assertEqual(keys["en"], keys["es"])
        self.assertGreaterEqual(len(keys["en"]), 20)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg",
                         "assets/logo.svg", "12740"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/scenarios.json"), encoding="utf-8") as fh:
            self.assertEqual(simulate(json.load(fh)["scenarios"])["count"], 3)

if __name__ == "__main__":
    unittest.main()
