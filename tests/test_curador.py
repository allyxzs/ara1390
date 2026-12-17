import json
import os
import sys
import threading
import unittest
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from curador_futuros.core import curate, demo, grafico_svg, level, priority
from curador_futuros.web import PAGE

ROOT = Path(__file__).resolve().parents[1]
KEYS = ['title', 'subtitle', 'hero', 'ranking', 'try', 'tryhint', 'run', 'score', 'ok', 'err', 'act_now', 'prepare', 'watch', 'selected', 'write_brief', 'find_signals', 'prototype', 'pair_opposite', 'review_yearly', 'close_gap', 'limits']


class CoreTests(unittest.TestCase):
    def test_demo_sorted_and_showcase(self):
        r = demo()
        self.assertEqual(len(r["items"]), 6)
        scores = [i["score"] for i in r["items"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertEqual(r["summary"]["selected"], 4)
        self.assertEqual(r["summary"]["themes"], 6)

    def test_showcase_theme_diverse(self):
        same = [{"name": f"S{i}", "theme": "cities", "horizon": 5,
                 "probability": 0.9 - i * 0.1, "impact": 90, "readiness": 10} for i in range(3)]
        other = {"name": "Other", "theme": "food", "horizon": 5,
                 "probability": 0.2, "impact": 40, "readiness": 90}
        r = curate(same + [other], showcase_size=2)
        picked = [i["name"] for i in r["items"] if i["selected"]]
        self.assertIn("Other", picked)

    def test_priority_formula(self):
        s = {"probability": 1.0, "impact": 100, "readiness": 0}
        self.assertEqual(priority(s), 100.0)
        self.assertEqual(level(55), "act_now")
        self.assertEqual(level(35), "prepare")
        self.assertEqual(level(34), "watch")

    def test_validation(self):
        with self.assertRaises(ValueError):
            curate([])
        with self.assertRaises(ValueError):
            curate([{"name": "A", "theme": "x", "horizon": 5, "probability": 1.5,
                     "impact": 50, "readiness": 50}])
        with self.assertRaises(ValueError):
            curate([{"name": "A", "theme": "x", "horizon": 0, "probability": 0.5,
                     "impact": 50, "readiness": 50}])

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class TrilingualTests(unittest.TestCase):
    def test_page_dictionaries_identical_keys(self):
        for k in KEYS:
            self.assertGreaterEqual(PAGE.count(f'"{k}":'), 3, k)

    def test_selector_and_preference(self):
        for s in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                  "localStorage", "ara1390-lang", "document.documentElement.lang", '||"en"']:
            self.assertIn(s, PAGE)

    def test_readmes_link_each_other(self):
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        pt = (ROOT / "README.pt-BR.md").read_text(encoding="utf-8")
        es = (ROOT / "README.es.md").read_text(encoding="utf-8")
        self.assertIn("README.pt-BR.md", en)
        self.assertIn("README.es.md", en)
        self.assertIn("assets/demo.gif", pt)
        self.assertIn("assets/demo.gif", es)


class ServerTests(unittest.TestCase):
    def test_health_demo_and_curate(self):
        from http.server import ThreadingHTTPServer
        from curador_futuros.server import Handler
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r), {"ok": True, "agente": "ara1390", "porta": 13900})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(len(json.load(r)["items"]), 6)
            body = json.dumps({"scenarios": [{"name": "A", "theme": "x", "horizon": 5,
                                               "probability": 0.5, "impact": 80,
                                               "readiness": 40}]}).encode()
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/curate", data=body,
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(r.status, 200)
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as r:
                self.assertIn("ARA 1390", r.read().decode())
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
