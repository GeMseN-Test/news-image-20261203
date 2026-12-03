// main.ts — entrypoint: copy the pre-drawn image to /output/entry.png.
// The image itself is drawn by draw.py (Pillow) from stories.json;
// this program only places the finished file where the harness reads it.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const out = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(out, { recursive: true });
const here = dirname(fileURLToPath(import.meta.url));
copyFileSync(join(here, "entry.png"), join(out, "entry.png"));
