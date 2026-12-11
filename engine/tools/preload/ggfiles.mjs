// List or extract files from a PoE 2 Steam install (read only).
//   node ggfiles.mjs list <steamDir> [regex]            -> prints matching paths
//   node ggfiles.mjs extract <steamDir> <outDir> <regex> -> writes matching files under outDir
import { decompressSliceInBundle, decompressedBundleSize, readIndexBundle } from 'pathofexile-dat/bundles.js';
import { unpackPaths } from './node_modules/pathofexile-dat/dist/bundles/index-paths.js';
import * as loaders from './node_modules/pathofexile-dat/dist/cli/bundle-loaders.js';
import * as fs from 'node:fs/promises';
import * as path from 'node:path';

const [mode, steam, a3, a4] = process.argv.slice(2);
const bl = new loaders.SteamBundleLoader(steam);
const indexBin = await bl.fetchFile('_.index.bin');
const indexBundle = new Uint8Array(decompressedBundleSize(indexBin));
decompressSliceInBundle(indexBin, 0, indexBundle);
const idx = readIndexBundle(indexBundle);
const reps = new Uint8Array(decompressedBundleSize(idx.pathRepsBundle));
decompressSliceInBundle(idx.pathRepsBundle, 0, reps);
const all = unpackPaths(reps);
const re = new RegExp((mode === 'list' ? a3 : a4) ?? '.', 'i');
const hits = all.filter(p => re.test(p));
if (mode === 'list') {
  for (const p of hits) console.log(p);
  console.error(`${hits.length} of ${all.length} paths`);
} else {
  const loader = await loaders.FileLoader.create(new loaders.CachingBundleLoader(bl));
  let n = 0;
  for (const p of hits) {
    const buf = await loader.tryGetFileContents(p);
    if (!buf) { console.error('missing', p); continue; }
    const out = path.join(a3, p);
    await fs.mkdir(path.dirname(out), { recursive: true });
    await fs.writeFile(out, buf);
    n++;
  }
  console.error(`extracted ${n} of ${hits.length}`);
}
