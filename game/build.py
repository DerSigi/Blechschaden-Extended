#!/usr/bin/env python3
"""Erweitert das Original-Spiel reproduzierbar: original.html + patches/*.py -> blechschaden.html

Jede Patch-Datei definiert apply(s) -> s und ersetzt nur exakt gefundene Textstellen (sonst Abbruch).
So bleibt nachvollziehbar, was am Original geändert wurde, und eine neue Version des Originals
lässt sich erneut erweitern.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


class Patch:
    def __init__(self, s, name):
        self.s, self.name = s, name

    def sub(self, old, new, count=1):
        n = self.s.count(old)
        if n != count:
            raise SystemExit(f'[{self.name}] erwartet {count}x, gefunden {n}x:\n{old[:200]}')
        self.s = self.s.replace(old, new)

    def before(self, anchor, text):
        self.sub(anchor, text + anchor)

    def after(self, anchor, text):
        self.sub(anchor, anchor + text)


def main():
    s = (HERE / 'original.html').read_text(encoding='utf-8')
    for f in sorted((HERE / 'patches').glob('p*.py')):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        p = Patch(s, f.stem)
        mod.apply(p)
        s = p.s
        print('angewendet:', f.name)
    out = HERE / 'blechschaden.html'
    out.write_text(s, encoding='utf-8')
    print('geschrieben:', out, len(s), 'Zeichen')


if __name__ == '__main__':
    sys.path.insert(0, str(HERE))
    main()
