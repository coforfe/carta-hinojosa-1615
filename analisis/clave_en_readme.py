#!/usr/bin/env python3
"""Escribe la clave en los dos README desde analisis/tabla_v1.tsv. Uso: python3 -I analisis/clave_en_readme.py ."""
import csv, re, sys, pathlib
R = pathlib.Path(sys.argv[1])
T = {r['signo']: (r['valor'], r['origen']) for r in csv.DictReader(open(R/'analisis/tabla_v1.tsv', encoding='utf-8'), delimiter='\t')}
def m(g): return g if T[g][1] == '1610' else (f'**{g}**' if T[g][1] == '1615' else f'*{g}?*')
num = lambda g: int(re.match(r'\d+', g)[0]) if g[0].isdigit() else 999
letras, sil, pal, gancho = {}, [], [], []
for g, (v, o) in T.items():
    if g.endswith('~'): gancho.append(g)
    elif len(v) == 1 and v != '·': letras.setdefault(v, []).append(g)
    elif g.isdigit() and int(g) < 99: sil.append(g)
    elif g.isdigit() or g in ('pa', 'go', 'he') or not re.fullmatch(r'[a-zJ][aeiou]', g): pal.append(g)
    else: sil.append(g)
filas = {}
for g in sil: filas.setdefault('num' if g.isdigit() else g[0], []).append(g)
def tabla(en):
    o = ['| Letter | Signs |' if en else '| Letra | Signos |', '|:---:|:---:|']
    for v in sorted(letras): o.append(f"| {v} | {' · '.join(m(g) for g in sorted(letras[v], key=lambda g: (num(g), g)))} |")
    o += ['', '| Syllables | |' if en else '| Sílabas | |', '|:---:|:---:|']
    n = sorted(filas.pop('num'), key=int)
    for i in range(0, len(n), 10): o.append('| ' + f'{n[i]}-{n[min(i+9, len(n)-1)]}' + ' | ' + ' · '.join(f'{m(g)} {T[g][0]}' for g in n[i:i+10]) + ' |')
    for k in sorted(filas): o.append(f"| {k}… | " + ' · '.join(f'{m(g)} {T[g][0]}' for g in sorted(filas[k], key=lambda g: 'aeiou'.index(g[-1]))) + ' |')
    filas['num'] = n
    o += ['', ('**Words:** ' if en else '**Palabras:** ') + ' · '.join(f'{m(g)} {T[g][0]}' if T[g][0] != '·' else m(g) + (' not read' if en else ' sin leer') for g in sorted(pal, key=lambda g: (num(g), g.lower()))) + '.']
    o += ['', ('**Numbers with a hook above (~):** ' if en else '**Números con un gancho encima (~):** ') + ' · '.join(f'{m(g)} {T[g][0]}' for g in sorted(gancho, key=num)) + '.']
    return '\n'.join(o)
for f, en in (('README.es.md', 0), ('README.md', 1)):
    p = R/f; s = p.read_text(encoding='utf-8')
    assert s.count('<!-- clave -->') == 1
    p.write_text(re.sub(r'<!-- clave -->.*?<!-- /clave -->', lambda _: '<!-- clave -->\n'+tabla(en)+'\n<!-- /clave -->', s, flags=re.S), encoding='utf-8')
