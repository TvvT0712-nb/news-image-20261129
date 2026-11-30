// Entry for make.fun competition news-image-20261129.
//
// The program copies the image this repository holds (entry.png) to the
// grader's output directory. The image was drawn for this entry by a
// Pillow script in this repository (draw_image.py): a one-day newspaper
// front page summing up Sunday 29 November 2026, with the date named
// prominently and six verified stories of that day.
//
// Deterministic: every run writes the same bytes. No network access,
// no environment secrets, no dependencies beyond the Node standard library.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
