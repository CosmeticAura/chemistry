import json, re
rows = json.load(open('pubchem.json'))['Table']['Row']
E = {int(r['Cell'][0]): r['Cell'] for r in rows}
sym = {c[1]: z for z, c in E.items()}
def expand(cfg):
    m = re.match(r'\[(\w+)\]\s*(.*)', cfg)
    return (expand(E[sym[m.group(1)]][5]) + ' ' + m.group(2)) if m else cfg
def shells(z):
    n = {}
    for o in re.findall(r'(\d)([spdf])(\d+)', expand(E[z][5])):
        n[int(o[0])] = n.get(int(o[0]), 0) + int(o[2])
    return '-'.join(str(n[k]) for k in sorted(n)), sum(n.values())
def pos(z):
    for p, (a, b) in enumerate([(1,2),(3,10),(11,18),(19,36),(37,54),(55,86),(87,118)], 1):
        if a <= z <= b: break
    i = z - a
    if p == 1: return p, (1 if z == 1 else 18)
    if p in (2, 3): return p, (i + 1 if i < 2 else i + 11)
    if p in (4, 5): return p, i + 1
    if i < 2: return p, i + 1
    if i < 17: return p, None  # lanthanide or actinide row
    return p, i - 13
out = []
for z in range(1, 119):
    c = E[z]; p, g = pos(z); sh, tot = shells(z)
    m = float(c[3]); mass = round(m, 3) if m < 100 else round(m, 2)
    ie = round(float(c[8]) * 96.485) if c[8] else None
    out.append([z, c[1], c[2], mass, c[5], float(c[6]) if c[6] else None, int(c[7]) if c[7] else None, ie, c[10], c[11], c[15], p, g, sh])
    assert tot == z or z > 103, (z, tot)
js = json.dumps(out, separators=(',', ':'), ensure_ascii=False)
open('pt.json', 'w').write(js); print(len(js), 'bytes')
for z in (1, 6, 11, 17, 26, 29, 57, 79, 92):
    print(out[z - 1])
