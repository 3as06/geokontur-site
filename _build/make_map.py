# -*- coding: utf-8 -*-
"""Строит _build/russia-map.json (контуры регионов для блока «География присутствия»).
Нужен, только если требуется перерисовать саму карту; цвет регионов меняется в build.py (GEO_DISTRICTS / GEO_EXTRA).
Источник: Natural Earth, ne_10m_admin_1_states_provinces.geojson (public domain).
Запуск: python _build/make_map.py путь/к/файлу.geojson"""
import json, math, os, sys
from collections import defaultdict

W = 1240
TOL = 0.55        # упрощение линий, px
MIN_AREA = 1.2    # мелкие острова, px²
DISTRICTS = {'ЦФО': 'Центральный', 'СЗФО': 'Северо-Западный', 'ЮФО': 'Южный', 'СКФО': 'Северо-Кавказский',
             'ПФО': 'Приволжский', 'УФО': 'Уральский', 'СФО': 'Сибирский', 'ДФО': 'Дальневосточный', 'НР': 'Новые регионы'}
FO = {
 'ЦФО': 'BEL BRY VLA VOR IVA KLU KOS KRS LIP MOS MOW ORL RYA SMO TAM TVE TUL YAR',
 'СЗФО': 'KR KO ARK VLG KGD LEN MUR NGR PSK NEN SPE',
 'ЮФО': 'AD KL KDA AST VGG ROS CR SEV',
 'СКФО': 'DA IN KB KC SE CE STA',
 'ПФО': 'BA ME MO TA UD CU PER KIR NIZ ORE PNZ SAM SAR ULY',
 'УФО': 'KGN SVE TYU KHM CHE YAN',
 'СФО': 'AL TY KK ALT KYA IRK KEM NVS OMS TOM',
 'ДФО': 'BU SA PRI KHA AMU KAM MAG SAK YEV CHU ZAB',
}
CODE = {'RU-' + c: k for k, v in FO.items() for c in v.split()}
UA = {'UA-43': 'ЮФО', 'UA-40': 'ЮФО', 'UA-14': 'НР', 'UA-09': 'НР', 'UA-23': 'НР', 'UA-65': 'НР'}
CODE.update(UA)

def proj(lon, lat, l0=100, p1=52, p2=64, p0=56):
    if lon < -60: lon += 360
    r = math.radians
    n = math.log(math.cos(r(p1)) / math.cos(r(p2))) / math.log(math.tan(math.pi/4 + r(p2)/2) / math.tan(math.pi/4 + r(p1)/2))
    F = math.cos(r(p1)) * math.tan(math.pi/4 + r(p1)/2) ** n / n
    rho = F / math.tan(math.pi/4 + r(lat)/2) ** n
    rho0 = F / math.tan(math.pi/4 + r(p0)/2) ** n
    t = n * r(lon - l0)
    return rho * math.sin(t), rho * math.cos(t) - rho0

def dp(pts, tol):
    keep = {0, len(pts) - 1}; st = [(0, len(pts) - 1)]
    while st:
        a, b = st.pop()
        (x1, y1), (x2, y2) = pts[a], pts[b]
        L = math.hypot(x2 - x1, y2 - y1); best, bi = tol, None
        for k in range(a + 1, b):
            x, y = pts[k]
            d = abs((x2-x1)*(y1-y) - (x1-x)*(y2-y1)) / L if L > 1e-9 else math.hypot(x-x1, y-y1)
            if d > best: best, bi = d, k
        if bi is not None:
            keep.add(bi); st += [(a, bi), (bi, b)]
    return [pts[k] for k in sorted(keep)]

def unseam(rings):
    """Склеивает части региона, разрезанные по 180-му меридиану (Чукотка)."""
    seam = [r for r in rings if sum(p[0] == 180 for p in r) >= 2]
    if not seam: return rings
    lats = sorted({p[1] for r in seam for p in r if p[0] == 180})
    edges = set()
    for r in seam:
        for a, b in zip(r, r[1:] + r[:1]):
            chain = [a, b]
            if a[0] == b[0] == 180:   # дробим шов по всем его точкам, чтобы отрезки совпали
                lo, hi = sorted((a[1], b[1])); mid = [(180.0, v) for v in lats if lo <= v <= hi]
                chain = mid if a[1] < b[1] else mid[::-1]
            for e in zip(chain, chain[1:]):
                if e[0] == e[1]: continue
                if e[::-1] in edges: edges.discard(e[::-1])
                else: edges.add(e)
    nxt = defaultdict(list)
    for a, b in edges: nxt[a].append(b)
    out = []
    while nxt:
        st = cur = next(iter(nxt)); ring = []
        while True:
            ring.append(cur); n = nxt[cur].pop()
            if not nxt[cur]: del nxt[cur]
            cur = n
            if cur == st or cur not in nxt: break
        out.append(ring)
    return [r for r in rings if r not in seam] + out

def area(p): return sum(p[k-1][0]*p[k][1] - p[k][0]*p[k-1][1] for k in range(len(p))) / 2

def main(src):
    d = json.load(open(src, encoding='utf-8'))
    regs = []
    for f in (d['features'] if isinstance(d, dict) else d):
        p = f['properties']; c = p['iso_3166_2']
        if not (p['admin'] == 'Russia' or c in UA): continue
        if c not in CODE: print('нет округа для', c, p['name_ru']); continue
        g = f['geometry']; polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
        rings = [[(180.0 if abs(a) > 179.9999 else round(a, 5), round(b, 4)) for a, b, *_ in r][:-1] for q in polys for r in q]
        regs.append([c, p['name_ru'], CODE[c], unseam(rings)])
    missing = set(CODE) - {r[0] for r in regs}
    if missing: print('не найдены:', sorted(missing))

    P = {pt: proj(*pt) for r in regs for ring in r[3] for pt in ring}
    xs = [v[0] for v in P.values()]; ys = [v[1] for v in P.values()]
    k = (W - 10) / (max(xs) - min(xs)); x0, y0 = min(xs), min(ys)
    S = lambda v: ((v[0] - x0) * k + 5, (v[1] - y0) * k + 5)
    P = {a: S(b) for a, b in P.items()}

    # узлы — точки, где меняется набор соседних регионов: общие границы упрощаются одинаково, без щелей
    own = defaultdict(set)
    for n, r in enumerate(regs):
        for ring in r[3]:
            for pt in ring: own[pt].add(n)
    out = []
    for n, (c, name, fo, rings) in enumerate(regs):
        dd = []; big = (0, None)
        for ring in rings:
            full = [P[p] for p in ring]; A = abs(area(full))
            if A < MIN_AREA: continue
            m = len(ring)
            node = [j for j in range(m) if own[ring[j]] != own[ring[j-1]] or own[ring[j]] != own[ring[(j+1) % m]]]
            if len(node) < 2:
                a = min(range(m), key=lambda j: ring[j]); b = max(range(m), key=lambda j: ring[j]); node = sorted({a, b})
            res = []
            for q, a in enumerate(node):
                b = node[(q + 1) % len(node)]
                idx = [(a + t) % m for t in range(((b - a) % m or m) + 1)]
                arc = [ring[j] for j in idx]; rev = arc[0] > arc[-1]
                if rev: arc.reverse()
                s = dp([P[p] for p in arc], TOL)
                if rev: s.reverse()
                res += s[:-1]
            o = []
            for x, y in res:
                t = (round(x, 1), round(y, 1))
                if not o or o[-1] != t: o.append(t)
            if len(o) < 3: continue
            if A > big[0]: big = (A, (sum(p[0] for p in o)/len(o), sum(p[1] for p in o)/len(o)))
            dd.append('M' + ' '.join('%g,%g' % t for t in o) + 'z')
        if dd: out.append({'id': c, 'name': name, 'fo': fo, 'c': [round(v) for v in big[1]], 'd': ''.join(dd)})
        else: print('слишком мал:', c, name)
    H = math.ceil((max(ys) - y0) * k + 10)
    msk = [round(v, 1) for v in S(proj(37.62, 55.75))]
    dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'russia-map.json')
    json.dump({'w': W, 'h': H, 'moscow': msk, 'districts': DISTRICTS, 'regions': out},
              open(dst, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
    print(len(out), 'регионов,', W, 'x', H, ',', os.path.getsize(dst) // 1024, 'КБ')

if __name__ == '__main__': main(sys.argv[1])
