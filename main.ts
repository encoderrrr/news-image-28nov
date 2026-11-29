// Entry for make.fun news-image-20261128: "Sum up 28 November's world
// news in one image". The front page (entry.png, drawn in code by
// compose.py and shipped in this repository) is copied to the output
// directory the grader provides. Node 22, standard library only, no
// network, no arguments. Deterministic: the same bytes in, the same
// bytes out, on every run.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = dirname(fileURLToPath(import.meta.url));
const destDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(destDir, { recursive: true });

const source = join(root, "entry.png");
const data = readFileSync(source);

// The gate only accepts a whole PNG or JPEG of at most 1 MiB and at most
// 1024x1024 pixels. Refuse loudly here instead of shipping a bad file.
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = PNG_MAGIC.every((byte, i) => data[i] === byte);
if (!isPng) throw new Error("entry.png is not a PNG file");
if (data.length > 1048576) {
  throw new Error(`entry.png is ${data.length} bytes, over the 1 MiB cap`);
}
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}

copyFileSync(source, join(destDir, "entry.png"));

// Confirm the copy is byte-identical to the source, so a partial write
// can never pass silently as a valid entry.
const written = readFileSync(join(destDir, "entry.png"));
if (!written.equals(data)) {
  throw new Error("entry.png copy differs from the source file");
}
