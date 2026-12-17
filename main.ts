// Deny Everything: The Golden Retriever Sofa Cushion Contest
//
// A golden retriever sits proudly in the exploded centre cushion of a
// teal sofa, white stuffing everywhere -- on the arms, on the floor,
// floating in the air, and on top of his head like a hat. Half-lidded
// eyes glance sideways, brows raised in innocence, tiny smug smile.
// He has never seen this cushion before in his life.
//
// The grader runs in a slim image with no system fonts and no PIL
// guarantee, so rendering the cartoon there would be fragile. The
// artwork is pre-rendered locally by render.py (Pillow, supersampled
// and downscaled to 1024x1024) and bundled as entry.png; this program
// simply copies it to the output directory. Node standard library
// only: no dependencies, no network, no fonts, deterministic output.

import {
  copyFileSync,
  existsSync,
  mkdirSync,
  openSync,
  readSync,
  closeSync,
  statSync,
} from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

// The bundled entry.png normally sits next to main.ts, but fall back
// to the current working directory in case the grader copies files
// around before running us.
const here = dirname(fileURLToPath(import.meta.url));
const candidates = [
  join(here, "entry.png"),
  resolve(process.cwd(), "entry.png"),
  resolve(process.cwd(), "deny-everything-retriever-entry", "entry.png"),
];
const source = candidates.find((candidate) => existsSync(candidate));

if (!source) {
  console.error("entry.png not found. Looked in:");
  for (const candidate of candidates) console.error("  - " + candidate);
  process.exit(1);
}

// The gate wants a whole PNG of at most 1 MiB; refuse to emit an
// oversized artifact rather than failing silently downstream.
const size = statSync(source).size;
if (size > 1024 * 1024) {
  console.error(`entry.png is ${size} bytes, over the 1 MiB gate cap`);
  process.exit(1);
}

// Sanity-check the PNG signature and IHDR dimensions (1024x1024) so a
// truncated or swapped artifact fails loudly here, not at the gate.
const header = Buffer.alloc(24);
const fd = openSync(source, "r");
readSync(fd, header, 0, 24, 0);
closeSync(fd);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngMagic.every((byte, i) => header[i] === byte)) {
  console.error("entry.png does not start with the PNG signature");
  process.exit(1);
}
const width = header.readUInt32BE(16);
const height = header.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  console.error(`entry.png is ${width}x${height}, expected 1024x1024`);
  process.exit(1);
}

// The grader tells us where to write via MAKEFUN_OUTPUT_DIR; when run
// by hand without it, fall back to the conventional /output directory.
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outputDir, { recursive: true });

const destination = join(outputDir, "entry.png");
copyFileSync(source, destination);
console.log(`Wrote ${destination} (${size} bytes, copied from ${source})`);
