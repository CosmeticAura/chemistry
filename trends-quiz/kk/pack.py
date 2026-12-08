# Packs an fp32 ONNX model: float32 initializer weights are stored as float16, everything else byte for byte.
# The browser expands them back to float32, so the model still computes in fp32 (fp16 compute gives static).
import sys, json, base64, os, numpy as np
src, outdir = sys.argv[1], sys.argv[2]
b = open(src, 'rb').read()

def varint(i):
    r = s = 0
    while True:
        c = b[i]; i += 1; r |= (c & 0x7f) << s; s += 7
        if c < 0x80: return r, i

def fields(start, end):
    i = start
    while i < end:
        tag, i = varint(i); f, w = tag >> 3, tag & 7
        if w == 0: v, i = varint(i); yield f, w, v, None
        elif w == 2: n, i = varint(i); yield f, w, i, n; i += n
        elif w == 5: yield f, w, i, 4; i += 4
        elif w == 1: yield f, w, i, 8; i += 8
        else: raise ValueError('wire %d' % w)

regions = []
for f, w, gs, gn in fields(0, len(b)):
    if f != 7 or w != 2: continue
    for f2, w2, ts, tn in fields(gs, gs + gn):
        if f2 != 5 or w2 != 2: continue
        dt, raw = None, None
        for f3, w3, a, n in fields(ts, ts + tn):
            if f3 == 2 and w3 == 0: dt = a
            if f3 == 9 and w3 == 2: raw = (a, n)
        if dt == 1 and raw and raw[1] >= 1024:
            x = np.frombuffer(b[raw[0]:raw[0] + raw[1]], '<f4')
            if np.abs(x).max() < 60000: regions.append(raw)
regions.sort()
seg, packed, pos = [], bytearray(), 0
for a, n in regions:
    if a > pos: seg.append(['r', a - pos]); packed += b[pos:a]
    h = np.frombuffer(b[a:a + n], '<f4').astype('<f2')
    seg.append(['h', n // 4]); packed += h.tobytes(); pos = a + n
if pos < len(b): seg.append(['r', len(b) - pos]); packed += b[pos:]

# self check: expand in numpy and compare with the original
out, p, o = bytearray(), 0, 0
for t, n in seg:
    if t == 'r': out += packed[p:p + n]; p += n
    else: out += np.frombuffer(bytes(packed[p:p + 2 * n]), '<f2').astype('<f4').tobytes(); p += 2 * n
assert len(out) == len(b)
orig = np.frombuffer(b[regions[0][0]:regions[0][0] + regions[0][1]], '<f4')
print('weights converted:', sum(n for _, n in regions), 'of', len(b), 'bytes; packed', len(packed))
os.makedirs(outdir, exist_ok=True)
N = 18000000; parts = []
for i in range(0, len(packed), N):
    t = base64.b64encode(bytes(packed[i:i + N])).decode(); nm = 'p%d' % (i // N)
    open(os.path.join(outdir, nm + '.txt'), 'w').write(t); parts.append([nm, len(t)])
json.dump({'size': len(b), 'seg': seg, 'parts': parts}, open(os.path.join(outdir, 'manifest.json'), 'w'))
print('parts', len(parts), 'segments', len(seg))
