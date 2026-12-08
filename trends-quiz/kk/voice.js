// Kokoro voice for the tutor. Every file is served from this artifact, because the page may not fetch from Hugging Face.
const K = new URL('./', import.meta.url);
const HF = 'https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/';
const PARTS = ['m0', 'm1', 'm2', 'm3', 'm4', 'm5'];
const LEN = {f0:24000000,f1:24000000,f2:24000000,f3:24000000,f4:24000000,f5:24000000,f6:24000000,f7:24000000,f8:24000000,f9:1646320,m0:24000000,m1:24000000,m2:24000000,m3:24000000,m4:24000000,m5:3148156,af_heart:696320};
// Full precision model, packed: its float32 weights are stored as float16 and expanded here (fp16 math gave static).
const PACK = {"size":325532232,"seg":[["r",660386],["h",22784],["r",55],["h",91136],["r",299],["h",131072],["r",59],["h",1024],["r",66],["h",131072],["r",59],["h",1024],["r",66],["h",131072],["r",59],["h",1024],["r",56],["h",131072],["r",49],["h",1024],["r",56],["h",131072],["r",49],["h",1024],["r",56],["h",131072],["r",49],["h",1024],["r",56],["h",65536],["r",49],["h",512],["r",56],["h",65536],["r",49],["h",512],["r",56],["h",65536],["r",49],["h",512],["r",55],["h",131072],["r",48],["h",1024],["r",55],["h",131072],["r",48],["h",1024],["r",55],["h",131072],["r",48],["h",1024],["r",55],["h",65536],["r",48],["h",512],["r",55],["h",65536],["r",48],["h",512],["r",55],["h",65536],["r",48],["h",512],["r",56],["h",131584],["r",49],["h",1028],["r",56],["h",262144],["r",49],["h",2048],["r",58],["h",279040],["r",51],["h",2180],["r",58],["h",262144],["r",51],["h",2048],["r",58],["h",279040],["r",51],["h",2180],["r",58],["h",262144],["r",51],["h",2048],["r",58],["h",279040],["r",51],["h",2180],["r",58],["h",262144],["r",51],["h",2048],["r",58],["h",279040],["r",51],["h",2180],["r",58],["h",131072],["r",51],["h",1024],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",65536],["r",67],["h",512],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",74],["h",32768],["r",67],["h",256],["r",137],["h",1310720],["r",46],["h",512],["r",8872],["h",65536],["r",47],["h",512],["r",46],["h",512],["r",337],["h",1310720],["r",46],["h",512],["r",67],["h",256],["r",47],["h",512],["r",46],["h",512],["r",1315],["h",98304],["r",62],["h",1310720],["r",46],["h",512],["r",66],["h",768],["r",83],["h",589824],["r",37],["h",589824],["r",37],["h",589824],["r",47],["h",512],["r",46],["h",512],["r",92],["h",768],["r",90],["h",768],["r",92],["h",768],["r",191],["h",1048576],["r",37],["h",524288],["r",32],["h",4096],["r",68],["h",512],["r",543],["h",589824],["r",92],["h",768],["r",98],["h",768],["r",96],["h",768],["r",37],["h",1572864],["r",80],["h",2048],["r",443],["h",1572864],["r",87],["h",768],["r",100],["h",768],["r",98],["h",768],["r",35],["h",393216],["r",38],["h",512],["r",351],["h",1310720],["r",37],["h",524288],["r",32],["h",4096],["r",72],["h",512],["r",72],["h",512],["r",37],["h",1310720],["r",37],["h",524288],["r",32],["h",4096],["r",37],["h",1310720],["r",37],["h",524288],["r",32],["h",4096],["r",37],["h",1310720],["r",37],["h",524288],["r",32],["h",4096],["r",34],["h",25600],["r",480],["h",32768],["r",335],["h",1310720],["r",37],["h",524288],["r",32],["h",4096],["r",100],["h",786432],["r",46],["h",512],["r",47],["h",786432],["r",45],["h",512],["r",50],["h",786432],["r",46],["h",512],["r",49],["h",786432],["r",45],["h",512],["r",155],["h",131072],["r",47],["h",131072],["r",43],["h",1536],["r",45],["h",512],["r",42],["h",1536],["r",44],["h",512],["r",48],["h",393216],["r",46],["h",256],["r",47],["h",393216],["r",45],["h",256],["r",48],["h",196608],["r",46],["h",256],["r",47],["h",196608],["r",45],["h",256],["r",46],["h",196608],["r",46],["h",256],["r",45],["h",196608],["r",45],["h",256],["r",48],["h",196608],["r",46],["h",256],["r",47],["h",196608],["r",45],["h",256],["r",49],["h",256],["r",92],["h",256],["r",429],["h",526336],["r",644],["h",1579008],["r",46],["h",1024],["r",342],["h",3145728],["r",46],["h",1024],["r",62],["h",1116160],["r",485],["h",3348480],["r",48],["h",1024],["r",183],["h",67584],["r",57],["h",256],["r",63],["h",2816],["r",631],["h",3145728],["r",48],["h",1024],["r",62],["h",1116160],["r",63],["h",256],["r",650],["h",256],["r",660],["h",458752],["r",64],["h",256],["r",73],["h",180224],["r",636],["h",3348480],["r",48],["h",1024],["r",63],["h",256],["r",652],["h",256],["r",651],["h",3145728],["r",48],["h",1024],["r",73],["h",458752],["r",64],["h",256],["r",73],["h",180224],["r",638],["h",1116160],["r",63],["h",256],["r",635],["h",3348480],["r",48],["h",1024],["r",77],["h",256],["r",662],["h",458752],["r",64],["h",256],["r",73],["h",180224],["r",638],["h",3145728],["r",48],["h",1024],["r",63],["h",256],["r",637],["h",558080],["r",77],["h",256],["r",663],["h",458752],["r",64],["h",256],["r",74],["h",180224],["r",631],["h",3270],["r",47],["h",1090],["r",62],["h",1674240],["r",48],["h",512],["r",63],["h",256],["r",652],["h",256],["r",663],["h",458752],["r",64],["h",256],["r",74],["h",180224],["r",638],["h",786432],["r",48],["h",512],["r",61],["h",2621440],["r",49],["h",256],["r",63],["h",256],["r",652],["h",256],["r",663],["h",458752],["r",64],["h",256],["r",74],["h",180224],["r",639],["h",256],["r",63],["h",256],["r",63],["h",256],["r",75],["h",256],["r",75],["h",256],["r",75],["h",256],["r",73],["h",196608],["r",64],["h",256],["r",73],["h",458752],["r",64],["h",256],["r",75],["h",720896],["r",64],["h",256],["r",63],["h",256],["r",63],["h",256],["r",63],["h",256],["r",77],["h",256],["r",77],["h",256],["r",77],["h",256],["r",73],["h",196608],["r",64],["h",256],["r",73],["h",458752],["r",64],["h",256],["r",75],["h",720896],["r",64],["h",256],["r",63],["h",256],["r",63],["h",256],["r",63],["h",256],["r",77],["h",256],["r",77],["h",256],["r",77],["h",256],["r",73],["h",196608],["r",64],["h",256],["r",73],["h",458752],["r",64],["h",256],["r",75],["h",720896],["r",64],["h",256],["r",63],["h",256],["r",63],["h",256],["r",63],["h",256],["r",77],["h",256],["r",77],["h",256],["r",77],["h",256],["r",74],["h",196608],["r",64],["h",256],["r",74],["h",458752],["r",64],["h",256],["r",76],["h",720896],["r",64],["h",256],["r",63],["h",256],["r",63],["h",256],["r",63],["h",256],["r",77],["h",256],["r",77],["h",256],["r",77],["h",256],["r",74],["h",196608],["r",64],["h",256],["r",74],["h",458752],["r",64],["h",256],["r",76],["h",720896],["r",64],["h",256],["r",63],["h",256],["r",63],["h",256],["r",63],["h",256],["r",77],["h",256],["r",77],["h",256],["r",77],["h",256],["r",74],["h",196608],["r",64],["h",256],["r",74],["h",458752],["r",64],["h",256],["r",76],["h",720896],["r",64],["h",256],["r",120],["h",393216],["r",4233],["h",49152],["r",649],["h",114688],["r",649],["h",180224],["r",4141],["h",49152],["r",649],["h",114688],["r",649],["h",180224],["r",4141],["h",49152],["r",649],["h",114688],["r",649],["h",180224],["r",4142],["h",49152],["r",650],["h",114688],["r",650],["h",180224],["r",4142],["h",49152],["r",650],["h",114688],["r",650],["h",180224],["r",4142],["h",49152],["r",650],["h",114688],["r",650],["h",180224],["r",636],["h",19712],["r",275],["h",440],["r",221486]],"parts":[["p0",24000000],["p1",24000000],["p2",24000000],["p3",24000000],["p4",24000000],["p5",24000000],["p6",24000000],["p7",24000000],["p8",24000000],["p9",1664384]]};
for (const [k, n] of PACK.parts) LEN[k] = n;
// small JSON files are kept here: the artifact server changes .json files it serves
const JS = {"config.json": {"model_type": "style_text_to_speech_2"}, "tokenizer.json": {"version": "1.0", "truncation": null, "padding": null, "added_tokens": [], "normalizer": {"type": "Replace", "pattern": {"Regex": "[^$;:,.!?\u2014\u2026\"()\u201c\u201d \u0303\u02a3\u02a5\u02a6\u02a8\u1d5d\uab67AIOQSTWY\u1d4aabcdefhijklmnopqrstuvwxyz\u0251\u0250\u0252\u00e6\u03b2\u0254\u0255\u00e7\u0256\u00f0\u02a4\u0259\u025a\u025b\u025c\u025f\u0261\u0265\u0268\u026a\u029d\u026f\u0270\u014b\u0273\u0272\u0274\u00f8\u0278\u03b8\u0153\u0279\u027e\u027b\u0281\u027d\u0282\u0283\u0288\u02a7\u028a\u028b\u028c\u0263\u0264\u03c7\u028e\u0292\u0294\u02c8\u02cc\u02d0\u02b0\u02b2\u2193\u2192\u2197\u2198\u1d7b]"}, "content": ""}, "pre_tokenizer": {"type": "Split", "pattern": {"Regex": ""}, "behavior": "Isolated", "invert": false}, "post_processor": {"type": "TemplateProcessing", "single": [{"SpecialToken": {"id": "$", "type_id": 0}}, {"Sequence": {"id": "A", "type_id": 0}}, {"SpecialToken": {"id": "$", "type_id": 0}}], "special_tokens": {"$": {"id": "$", "ids": [0], "tokens": ["$"]}}}, "decoder": null, "model": {"vocab": {"$": 0, ";": 1, ":": 2, ",": 3, ".": 4, "!": 5, "?": 6, "\u2014": 9, "\u2026": 10, "\"": 11, "(": 12, ")": 13, "\u201c": 14, "\u201d": 15, " ": 16, "\u0303": 17, "\u02a3": 18, "\u02a5": 19, "\u02a6": 20, "\u02a8": 21, "\u1d5d": 22, "\uab67": 23, "A": 24, "I": 25, "O": 31, "Q": 33, "S": 35, "T": 36, "W": 39, "Y": 41, "\u1d4a": 42, "a": 43, "b": 44, "c": 45, "d": 46, "e": 47, "f": 48, "h": 50, "i": 51, "j": 52, "k": 53, "l": 54, "m": 55, "n": 56, "o": 57, "p": 58, "q": 59, "r": 60, "s": 61, "t": 62, "u": 63, "v": 64, "w": 65, "x": 66, "y": 67, "z": 68, "\u0251": 69, "\u0250": 70, "\u0252": 71, "\u00e6": 72, "\u03b2": 75, "\u0254": 76, "\u0255": 77, "\u00e7": 78, "\u0256": 80, "\u00f0": 81, "\u02a4": 82, "\u0259": 83, "\u025a": 85, "\u025b": 86, "\u025c": 87, "\u025f": 90, "\u0261": 92, "\u0265": 99, "\u0268": 101, "\u026a": 102, "\u029d": 103, "\u026f": 110, "\u0270": 111, "\u014b": 112, "\u0273": 113, "\u0272": 114, "\u0274": 115, "\u00f8": 116, "\u0278": 118, "\u03b8": 119, "\u0153": 120, "\u0279": 123, "\u027e": 125, "\u027b": 126, "\u0281": 128, "\u027d": 129, "\u0282": 130, "\u0283": 131, "\u0288": 132, "\u02a7": 133, "\u028a": 135, "\u028b": 136, "\u028c": 138, "\u0263": 139, "\u0264": 140, "\u03c7": 142, "\u028e": 143, "\u0292": 147, "\u0294": 148, "\u02c8": 156, "\u02cc": 157, "\u02d0": 158, "\u02b0": 162, "\u02b2": 164, "\u2193": 169, "\u2192": 171, "\u2197": 172, "\u2198": 173, "\u1d7b": 177}}}, "tokenizer_config.json": {"model_max_length": 512, "pad_token": "$", "tokenizer_class": "PreTrainedTokenizer", "unk_token": "$"}};
const realFetch = window.fetch.bind(window);

// Artifacts cannot serve .onnx or .bin, so those files are stored as base64 text and decoded here.
async function b64(url, name) {
  const r = await realFetch(url);
  if (!r.ok) throw new Error('voice file failed: ' + r.status);
  let t = await r.text();
  const n = LEN[name];
  if (t.length !== n) {
    // keep only the base64 we wrote if the server added anything around it
    const m = t.match(/[A-Za-z0-9+/=]{1000,}/);
    if (m && m[0].length === n) t = m[0];
    else throw new Error(name + ' is ' + t.length + ' chars, expected ' + n + ': ' + JSON.stringify(t.slice(0, 60)) + ' ... ' + JSON.stringify(t.slice(-60)));
  }
  const bin = atob(t), out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out;
}
const bytes = b => new Response(new Blob(b), { headers: { 'content-type': 'application/octet-stream', 'content-length': String(b.reduce((n, x) => n + x.length, 0)) } });

// The decoded model is kept in this browser's IndexedDB, so it downloads only once.
function idb() { return new Promise((ok, no) => { const r = indexedDB.open('kokoro', 1); r.onupgradeneeded = () => r.result.createObjectStore('f'); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); }); }
async function iget(k) { try { const d = await idb(); return await new Promise(ok => { const q = d.transaction('f').objectStore('f').get(k); q.onsuccess = () => ok(q.result); q.onerror = () => ok(undefined); }); } catch (e) { return undefined; } }
async function iput(k, v) { try { const d = await idb(); d.transaction('f', 'readwrite').objectStore('f').put(v, k); } catch (e) {} }
const HALF = (() => { const t = new Float32Array(65536); for (let h = 0; h < 65536; h++) { const e = (h >> 10) & 31, f = h & 1023, v = e === 0 ? f * 2 ** -24 : e === 31 ? (f ? NaN : Infinity) : (1 + f / 1024) * 2 ** (e - 15); t[h] = h >> 15 ? -v : v; } return t; })();
function expand(p) {
  const out = new Uint8Array(PACK.size); let i = 0, o = 0;
  for (const [t, n] of PACK.seg) {
    if (t === 'r') { out.set(p.subarray(i, i + n), o); i += n; o += n; continue; }
    const f = new Float32Array(n);
    for (let k = 0; k < n; k++, i += 2) f[k] = HALF[p[i] | (p[i + 1] << 8)];
    out.set(new Uint8Array(f.buffer), o); o += n * 4;
  }
  if (o !== PACK.size || i !== p.length) throw new Error('voice model unpack mismatch');
  return out;
}
async function model() {
  // the packed download is kept in IndexedDB, so it downloads only once
  let packed = await iget('f32pack');
  if (!(packed && packed.size)) {
    let done = 0;
    report('Downloading voice 0%');
    const b = await Promise.all(PACK.parts.map(async ([x]) => { const u = await b64(new URL('f32/' + x + '.txt', K), x); report('Downloading voice ' + Math.round(++done * 100 / PACK.parts.length) + '%'); return u; }));
    packed = new Blob(b);
    iput('f32pack', packed);
  }
  const m = expand(new Uint8Array(await packed.arrayBuffer()));
  return new Response(m, { headers: { 'content-type': 'application/octet-stream', 'content-length': String(m.length) } });
}

const seen = [];
// Returns the file for a Hugging Face url from this artifact, or null for any other url.
async function serve(s) {
  if (!s.startsWith(HF)) return null;
  seen.push(s.slice(HF.length));
  const p = s.slice(HF.length);
  // the model is split in parts because one artifact file is capped at 32 MiB
  if (p === 'onnx/model.onnx') return model();
  if (p.endsWith('.bin')) return bytes([await b64(new URL(p.replace(/\.bin$/, '.txt'), K), 'af_heart')]);
  if (JS[p]) return new Response(JSON.stringify(JS[p]), { headers: { 'content-type': 'application/json' } });
  throw new Error('voice file not packed: ' + p);
}
window.fetch = async (u, o) => {
  const s = typeof u === 'string' ? u : (u && u.url) || String(u);
  return (await serve(s)) || realFetch(u, o);
};

let ttsP = null, ctx = null;
const listeners = new Set();
function report(msg) { listeners.forEach(f => { try { f(msg); } catch (e) {} }); }

function load() {
  if (!ttsP) ttsP = (async () => {
    const { KokoroTTS, env } = await import(new URL('kokoro.web.js', K).href);
    try { env.wasmPaths = { mjs: new URL('ort.mjs', K).href, wasm: new URL('ort.wasm', K).href }; } catch (e) {}
    // Serve every model file through a custom cache, so the browser's own cache (which once kept a bad copy) is never used.
    const tf = env.tf;
    tf.allowLocalModels = false; tf.useBrowserCache = false; tf.useFSCache = false;
    tf.useCustomCache = true;
    tf.customCache = { match: async k => (await serve(String(k && k.url || k))) || undefined, put: async () => {} };
    const id = 'onnx-community/Kokoro-82M-v1.0-ONNX';
    // Runs on the graphics chip (WebGPU): about 10 times faster than the processor.
    // shortcut: no processor fallback, because the page is capped at 256 MiB and both models do not fit.
    if (!navigator.gpu) throw new Error('this browser has no WebGPU, so the voice cannot run here');
    const t = await KokoroTTS.from_pretrained(id, { dtype: 'fp32', device: 'webgpu' });
    // warm up once, silently, so the graphics chip is ready and the first real sentence starts fast
    report('Warming up voice');
    try { await t.generate('Ready.', { voice: 'af_heart' }); } catch (e) {}
    report('Voice ready');
    return t;
  })().catch(e => { ttsP = null; throw new Error((e && e.message || e) + ' | fetched: ' + seen.slice(-4).join(', ')); });
  return ttsP;
}

let tok = 0, srcs = [];
function unlock() { if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)(); ctx.resume(); }
function stop() { tok++; srcs.forEach(x => { try { x.stop(); } catch (e) {} }); srcs = []; report(''); }

// Speaks sentence by sentence: the next one is made while the current one plays.
async function say(text) {
  unlock(); stop();
  const my = ++tok;
  const clean = String(text || '').replace(/\*\*/g, '').replace(/\s+/g, ' ').trim();
  const parts = [];
  (clean.match(/[^.!?]+[.!?]*/g) || []).forEach(x => { x = x.trim(); if (!x) return; if (parts.length && parts[parts.length - 1].length < 25) parts[parts.length - 1] += ' ' + x; else parts.push(x); });
  if (!parts.length) return;
  report('Loading voice');
  const tts = await load();
  let endAt = 0;
  for (const p of parts) {
    if (my !== tok) return;
    if (!srcs.length) report('Getting ready to speak');
    const a = await tts.generate(p, { voice: 'af_heart' });
    if (my !== tok) return;
    const buf = ctx.createBuffer(1, a.audio.length, a.sampling_rate);
    buf.copyToChannel(a.audio, 0);
    const s = ctx.createBufferSource();
    s.buffer = buf; s.connect(ctx.destination);
    const at = Math.max(ctx.currentTime + 0.05, endAt);
    s.start(at); endAt = at + buf.duration; srcs.push(s);
    report('Speaking');
    s.onended = () => { if (my === tok && srcs[srcs.length - 1] === s && ctx.currentTime >= endAt - 0.1) { srcs = []; report(''); } };
  }
}

window.kokoro = { say, stop, load, unlock, on: f => listeners.add(f) };
window.dispatchEvent(new Event('kokoro-ready'));
