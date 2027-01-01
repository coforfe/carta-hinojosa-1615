#!/usr/bin/env python3
"""Lee la copia de la carta con la tabla y cuenta palabras enteras.
Uso: python3 -I analisis/lectura.py .   (escribe resultados/lectura_v1.txt y resultados/recuento_v1.txt)"""
import sys, re, csv, pathlib
R = pathlib.Path(sys.argv[1])
tab = {r['signo']: r for r in csv.DictReader(open(R/'analisis/tabla_v1.tsv', encoding='utf-8'), delimiter='\t')}
VOC = 'aeiou'
def val(t, usados, dudas):
    """valor de un signo de la copia; None si no tiene valor"""
    if t[-1] in '_T': return ''
    m = re.fullmatch(r'([A-Za-z0-9]+)(~?)(#?)(\+?)([ab]?)([_T]?)([?*]?)', t) if t not in tab else None
    if t in tab: base, cruz, mitad, nulo, duda = t, '', '', '', ''
    else:
        if not m: raise SystemExit('signo mal escrito: '+t)
        base = m[1]+m[2]+m[3]; cruz, mitad, nulo, duda = m[4], m[5], m[6], m[7]
    if nulo: return ''
    if base not in tab:
        dudas.append(t); return '·'
    usados.append(base)
    f = tab[base]
    if f['origen'] == 'inferido' or duda: dudas.append(t)
    v = f['valor']
    if cruz and not mitad: v = v+v if len(v) == 1 or base == 'fer' else (v[0]*2+v[1:] if base not in ('32',) else v+v)
    return v
lineas, pal = [], []
pag = ''
for l in open(R/'transcripcion/cifra_v1.txt', encoding='utf-8'):
    l = l.strip()
    if not l or l.startswith('#'): continue
    if l.startswith('@'): pag = l[1:]; n = 0; continue
    n += 1
    for w in l.split():
        if w.startswith('{'): pal.append([pag, n, w, 'claro']); continue
        sigue = w.endswith('='); w = w.rstrip('=')
        if pal and len(pal[-1]) == 5: pal[-1][2] += '.'+w; pal[-1].pop()
        else: pal.append([pag, n, w, 'cifra'])
        if sigue: pal[-1].append('sigue')
tot = ent = 0; sal = []; faltan = {}; con1610 = ntok = 0; ult = None
for pag, n, w, tipo in pal:
    if (pag, n) != ult: sal.append('\n%s %2d  ' % (pag, n)); ult = (pag, n)
    if tipo == 'claro': sal.append(w+' '); continue
    dudas, usados, out = [], [], ''
    for t in w.replace('[..]', '¬').split('.'):
        if t == '¬': dudas.append('[..]'); out += '[..]'; continue
        c = t.endswith('¬')
        if c: t = t[:-1]; dudas.append('[..]')
        v = '·' if c else val(t, usados, dudas)
        out += v + ('[..]' if c else '')
    for b in usados:
        ntok += 1; con1610 += tab[b]['origen'] == '1610'
    if out == '': continue            # solo signos sin valor
    tot += 1
    if dudas: sal.append('<%s> ' % out); [faltan.setdefault(d, []).append(out) for d in dudas]
    else: ent += 1; sal.append(out+' ')
txt = ''.join(sal).strip()+'\n'
(R/'resultados/lectura_v1.txt').write_text(txt, encoding='utf-8')
r = f'palabras en cifra: {tot}\nenteras: {ent} ({ent/tot:.3f})\nsignos con valor: {ntok}; con el valor de 1610 tal cual: {con1610} ({con1610/ntok:.3f})\n'
r += 'huecos por signo:\n' + ''.join(f'  {k}: {", ".join(v)}\n' for k, v in sorted(faltan.items()))
(R/'resultados/recuento_v1.txt').write_text(r, encoding='utf-8')
print(txt); print(r)
