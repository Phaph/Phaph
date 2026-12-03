// poe.ninja's builds search (/api/protected/...) is behind a Cloudflare bot block for scripts (403 "Attention
// Required" from the server and from Kyle's PC alike, 2026-12-02). A normal visit in a browser gets it. Run this in
// the devtools console (or a Claude-in-Chrome javascript call) on https://poe.ninja/poe2/builds/<league>; it prints
// the search's counts as JSON. Save that as a file and run:
//     python engine/tools/fetch_meta.py --counts that_file.json
// fetch_meta.py looks the names up itself (the dictionary calls are not blocked). Same shape as search_counts().
(async () => {
  const league = location.pathname.split('/')[3];
  const state = await (await fetch('/poe2/api/data/index-state')).json();
  const lg = state.buildLeagues.find(l => l.url === league || l.name.replace(/\s/g, '').toLowerCase() === league);
  const snaps = await (await fetch(`/poe2/api/data/snapshot-versions?league=${lg.url}`)).json();
  const { version, snapshotName } = snaps[0];
  const b = new Uint8Array(await (await fetch(
    `/api/protected/poe2/builds/${version}/search?overview=${snapshotName}`)).arrayBuffer());
  const fields = (b) => {
    const out = []; let i = 0;
    const varint = () => { let r = 0, m = 1, c; do { c = b[i++]; r += (c & 0x7f) * m; m *= 128; } while (c >= 0x80); return r; };
    while (i < b.length) {
      const key = varint(), f = Math.floor(key / 8), w = key & 7; let v;
      if (w === 0) v = varint();
      else if (w === 2) { const n = varint(); v = b.subarray(i, i + n); i += n; }
      else if (w === 1) { v = null; i += 8; } else if (w === 5) { v = null; i += 4; }
      else throw new Error('wire ' + w);
      out.push([f, v]);
    }
    return out;
  };
  const txt = (v) => new TextDecoder().decode(v);
  const result = fields(fields(b).find(([f]) => f === 1)[1]);
  const refs = {};
  for (const [f, v] of result) if (f === 6) { const d = Object.fromEntries(fields(v)); refs[txt(d[1])] = txt(d[2]); }
  const dims = {};
  for (const [f, v] of result) {
    if (f !== 2) continue;
    const dim = fields(v), name = txt(dim[0][1]);
    if (!['class', 'skills', 'items', 'keypassives'].includes(name)) continue;
    dims[name] = { dictionary: refs[txt(dim[1][1])], counts: dim.filter(([g]) => g === 3).map(([, e]) => {
      const d = Object.fromEntries(fields(e)); return [d[1] || 0, d[2] || 0]; }) };
  }
  return JSON.stringify({ league: lg.name, version, overview: snapshotName,
                          characters: result.find(([f]) => f === 1)[1], dims });
})();
