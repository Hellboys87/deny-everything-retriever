// Deny Everything: The Golden Retriever Sofa Cushion Contest
//
// The make.fun grader runs in a slim image with no system fonts and no
// PIL guarantee, so rendering the cartoon there would be fragile.
// Instead the artwork is pre-rendered locally by render.py and bundled
// as entry.png; this program simply copies it to the output directory.
// Node standard library only -- no dependencies, no network, no fonts.

import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

// Locate the bundled entry.png. It normally sits next to main.ts, but
// fall back to the current working directory in case the grader copies
// files around before running us.
const here = dirname(fileURLToPath(import.meta.url));
const candidates = [
  join(here, "entry.png"),
  resolve(process.cwd(), "entry.png"),
  resolve(process.cwd(), "deny-everything-retriever-entry", "entry.png"),
];
const source = candidates.find((candidate) => existsSync(candidate));

if (!source) {
  console.error(
    "entry.png not found. Looked in:\n" +
      candidates.map((candidate) => "  - " + candidate).join("\n"),
  );
  process.exit(1);
}

// The grader tells us where to write via MAKEFUN_OUTPUT_DIR; when run
// by hand without it, fall back to the conventional /output directory.
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outputDir, { recursive: true });

const destination = join(outputDir, "entry.png");
copyFileSync(source, destination);
console.log(`Wrote ${destination} (copied from ${source})`);
