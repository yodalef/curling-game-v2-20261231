// Aurora House hand-off entry (Node 22, standard library only).
// Copies this repository's static game/ and screenshots/ into the output
// directory (/output in the grader, MAKEFUN_OUTPUT_DIR elsewhere) and asks
// the vendored make.fun library to build dossier.json there. The caps below
// mirror the scorer's limits so an over-size entry fails loudly here first.
import { cpSync, existsSync, mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { buildDossier, DossierError, type DossierCaps } from './vendor/makefun-game.ts';

const root = fileURLToPath(new URL('.', import.meta.url));
const output = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

for (const required of ['game/index.html', 'screenshots']) {
  if (!existsSync(join(root, required))) {
    console.error(`Aurora House: missing ${required}; nothing handed in.`);
    process.exit(1);
  }
}

mkdirSync(output, { recursive: true });
cpSync(join(root, 'game'), join(output, 'game'), { recursive: true });
cpSync(join(root, 'screenshots'), join(output, 'screenshots'), { recursive: true });

const caps: DossierCaps = {
  text_max_bytes: 163840,
  screenshots: { max: 4, max_bytes: 262144 },
  game_max_files: 993,
  game_max_bytes: 50331648,
  game_path_max_bytes: 1000,
};

try {
  const dossier = buildDossier(output, caps);
  writeFileSync(join(output, 'dossier.json'), dossier);
  console.log(`Aurora House: game, screenshots and dossier.json (${dossier.length} bytes) written to ${output}`);
} catch (err) {
  if (err instanceof DossierError) {
    console.error(`Aurora House: dossier refused — ${err.message}`);
    console.error('Check screenshot count/size (max 4, each ≤256 KiB) and game/ file limits, then re-run.');
    process.exitCode = 1;
  } else {
    throw err;
  }
}
