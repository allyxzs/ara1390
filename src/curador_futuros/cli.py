"""CLI: demo | curate <file.json> | grafico [path] | serve | --version."""
import json
import sys

from . import __version__
from .core import curate, demo, grafico_svg

TITLES = {"en": "Possible Futures Curator", "pt": "Curador de Futuros Possíveis",
          "es": "Curador de Futuros Posibles"}


def print_result(result):
    for it in result["items"]:
        mark = "*" if it["selected"] else " "
        print(f"- {mark} {it['name']:<28} priority {it['score']:>5.1f} {it['level']:<8} {it['detail']}")
    s = result["summary"]
    print(f"{s['scenarios']} scenarios · {s['selected']} in showcase · {s['themes']} themes · mean expected {s['meanExpected']:.1f}")


def main(argv=None):
    raw = list(sys.argv[1:] if argv is None else argv)
    lang, args, i = "en", [], 0
    while i < len(raw):
        if raw[i] == "--lang" and i + 1 < len(raw):
            lang = raw[i + 1]
            i += 2
        else:
            args.append(raw[i])
            i += 1
    if not args:
        print("usage: ara1390 [--lang en|pt|es] demo|curate <file.json>|grafico [path]|serve|--version", file=sys.stderr)
        return 2
    cmd = args[0]
    try:
        if cmd in ("--version", "version"):
            print(f"ara1390 {__version__}")
        elif cmd == "demo":
            print(f"ARA 1390 — {TITLES.get(lang, TITLES['en'])} (demo, 2026-12-17)")
            print_result(demo())
        elif cmd == "curate":
            if len(args) < 2:
                raise ValueError("usage: ara1390 curate <file.json>")
            with open(args[1], encoding="utf-8") as f:
                payload = json.load(f)
            print(f"ARA 1390 — {TITLES.get(lang, TITLES['en'])}")
            print_result(curate(payload["scenarios"]))
        elif cmd == "grafico":
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as f:
                    f.write(grafico_svg())
                print(f"grafico written to {args[1]}")
            else:
                sys.stdout.write(grafico_svg())
        elif cmd == "serve":
            from .server import serve
            serve()
        else:
            print("usage: ara1390 [--lang en|pt|es] demo|curate <file.json>|grafico [path]|serve|--version", file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0
