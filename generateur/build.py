#!/usr/bin/env python3
"""Génère le pack : SVG individuels, module TypeScript pour FossFLOW, JSON et galerie de contrôle."""
import base64
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from icones import REG  # noqa: E402
import iso  # noqa: E402
from iso import Icon  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'pack')


def main():
    os.makedirs(os.path.join(OUT, 'svg'), exist_ok=True)
    collections = {}
    seen = set()
    problems = []
    for cat, iid, name, fn, mag in REG:
        iso.MAG = mag
        if iid in seen:
            problems.append(f'identifiant en double : {iid}')
        seen.add(iid)
        ic = Icon(iid, name)
        fn(ic)
        svg = ic.svg()
        if ic.overflow:
            problems.append(f'déborde de la largeur : {iid}')
        with open(os.path.join(OUT, 'svg', iid + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
        url = 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode('utf-8')).decode('ascii')
        collections.setdefault(cat, []).append({'id': iid, 'name': name, 'url': url, 'isIsometric': True})

    packs = [{'id': cat, 'name': cat, 'icons': icons} for cat, icons in collections.items()]
    with open(os.path.join(OUT, 'electronique.json'), 'w', encoding='utf-8') as f:
        json.dump(packs, f, ensure_ascii=False)
    with open(os.path.join(OUT, 'electronique.ts'), 'w', encoding='utf-8') as f:
        f.write('// Fichier généré par generateur/build.py : ne pas modifier à la main.\n')
        f.write('// eslint-disable-next-line @typescript-eslint/no-explicit-any\nconst electronicsPacks: any[] = ' + json.dumps(packs, ensure_ascii=False) + ';\n')
        f.write('export default electronicsPacks;\n')

    cards = []
    for cat, icons in collections.items():
        cards.append(f'<h2>{html.escape(cat)} <small>({len(icons)})</small></h2><div class="grid">')
        for ic in icons:
            cards.append(
                f'<figure><div class="tile"><svg class="dia" viewBox="0 0 2 1.158"><path d="M1 0 L2 .579 L1 1.158 L0 .579Z"/>'
                f'</svg><img src="{ic["url"]}" alt=""></div><figcaption>{html.escape(ic["name"])}'
                f'<code>{ic["id"]}</code></figcaption></figure>')
        cards.append('</div>')
    total = sum(len(v) for v in collections.values())
    page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Pack électronique FossFLOW</title>
<style>
body{{font-family:system-ui,sans-serif;background:#f6f7f9;color:#1d2330;margin:24px}}
h1{{font-size:22px}} h2{{font-size:17px;margin:28px 0 8px}} small{{color:#778}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:10px}}
figure{{margin:0;background:#fff;border:1px solid #e1e4ea;border-radius:8px;padding:8px}}
.tile{{position:relative;height:190px}}
.dia{{position:absolute;left:50%;top:62%;width:170px;transform:translate(-50%,-50%)}}
.dia path{{fill:#e9edf3;stroke:#c9d0da;stroke-width:.01}}
.tile img{{position:absolute;left:50%;top:62%;width:136px;transform:translate(-50%,-50%)}}
figcaption{{font-size:13px;text-align:center}} code{{display:block;color:#889;font-size:11px}}
</style></head><body><h1>Pack électronique et électrique pour FossFLOW — {total} icônes</h1>
<p>Chaque icône est posée sur une tuile, comme dans FossFLOW (largeur 0,8 tuile, centrée sur la tuile).</p>
{''.join(cards)}</body></html>'''
    with open(os.path.join(OUT, 'galerie.html'), 'w', encoding='utf-8') as f:
        f.write(page)

    print(f'{total} icônes dans {len(collections)} catégories')
    for p in problems:
        print('  ! ' + p)
    return 1 if any('double' in p for p in problems) else 0


if __name__ == '__main__':
    sys.exit(main())
