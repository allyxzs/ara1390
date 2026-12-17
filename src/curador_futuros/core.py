"""Core: priority scoring and theme-diverse portfolio selection of futures."""
from __future__ import annotations


def level(score: float) -> str:
    if score >= 55:
        return "act_now"
    if score >= 35:
        return "prepare"
    return "watch"


def priority(s: dict) -> float:
    expected = s["probability"] * s["impact"]
    return round(0.55 * expected + 0.25 * s["impact"] + 0.20 * (100 - s["readiness"]), 2)


def curate(scenarios: list[dict], showcase_size: int = 4) -> dict:
    if not scenarios:
        raise ValueError("no scenarios")
    for s in scenarios:
        if not s.get("name") or not s.get("theme"):
            raise ValueError("scenario without name/theme")
        if not (0 <= s["probability"] <= 1):
            raise ValueError(f"probability out of 0-1: {s['name']}")
        if not (0 <= s["impact"] <= 100 and 0 <= s["readiness"] <= 100):
            raise ValueError(f"impact/readiness out of 0-100: {s['name']}")
        if not (1 <= s["horizon"] <= 100):
            raise ValueError(f"horizon out of 1-100: {s['name']}")
    items = []
    for s in scenarios:
        score = priority(s)
        actions = ["write_brief", "find_signals"]
        if s["readiness"] < 45:
            actions.insert(0, "close_gap")
        if score >= 55:
            actions.insert(0, "prototype")
        actions += ["pair_opposite", "review_yearly"]
        items.append({
            "name": s["name"], "score": score, "level": level(score),
            "detail": f"{s['theme']} · {s['horizon']}y · p={s['probability']:.2f}",
            "actions": actions[:3], "theme": s["theme"], "horizon": s["horizon"],
            "expected": round(s["probability"] * s["impact"], 2), "selected": False,
        })
    items.sort(key=lambda i: (-i["score"], i["name"]))
    # Diverse showcase: first pass one per theme, then fill by priority.
    picked, themes = [], set()
    for it in items:
        if len(picked) >= showcase_size:
            break
        if it["theme"] not in themes:
            picked.append(it)
            themes.add(it["theme"])
    for it in items:
        if len(picked) >= showcase_size:
            break
        if it not in picked:
            picked.append(it)
    for it in picked:
        it["selected"] = True
    summary = {
        "scenarios": len(items),
        "selected": len(picked),
        "themes": len({i["theme"] for i in items}),
        "meanExpected": round(sum(i["expected"] for i in items) / len(items), 2),
        "actNow": sum(1 for i in items if i["level"] == "act_now"),
    }
    return {"items": items, "summary": summary}


def demo_scenarios() -> list[dict]:
    return [
        {"name": "15-minute neighborhoods", "theme": "cities", "horizon": 10, "probability": 0.65, "impact": 78, "readiness": 45},
        {"name": "Local food webs", "theme": "food", "horizon": 8, "probability": 0.55, "impact": 70, "readiness": 60},
        {"name": "AI tutors for all", "theme": "education", "horizon": 5, "probability": 0.8, "impact": 85, "readiness": 35},
        {"name": "Water reuse everywhere", "theme": "water", "horizon": 12, "probability": 0.5, "impact": 90, "readiness": 30},
        {"name": "Four-day workweek", "theme": "work", "horizon": 6, "probability": 0.45, "impact": 62, "readiness": 55},
        {"name": "Orbital debris cleanup", "theme": "space", "horizon": 15, "probability": 0.3, "impact": 58, "readiness": 20},
    ]


def demo() -> dict:
    return curate(demo_scenarios())


def grafico_svg() -> str:
    items = demo()["items"]
    h = 70 + 44 * len(items)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{h}" viewBox="0 0 880 {h}">',
        f'<rect width="880" height="{h}" fill="#050d16"/>',
        f'<text x="36" y="42" font-family="sans-serif" font-size="24" font-weight="bold" fill="#ecfeff">ARA 1390 — Possible Futures Curator</text>',
    ]
    for i, it in enumerate(items):
        y = 66 + i * 44
        w = min(100.0, max(4.0, it["score"])) * 4.4
        parts.append(f'<text x="36" y="{y + 18}" font-family="sans-serif" font-size="15" fill="#a5c8d8">{it["name"]}</text>')
        parts.append(f'<rect x="330" y="{y}" width="440" height="20" rx="10" fill="#ffffff22"/>')
        parts.append(f'<rect x="330" y="{y}" width="{w:.1f}" height="20" rx="10" fill="#22d3ee"/>')
        parts.append(f'<text x="782" y="{y + 17}" font-family="sans-serif" font-size="15" fill="#ecfeff">{it["score"]:.1f}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
