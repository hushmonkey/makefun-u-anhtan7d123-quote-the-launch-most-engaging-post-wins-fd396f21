// Copy POST.json to /output for the gate. Rewritten by the agent in-session.
import { copyFileSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(OUTPUT_DIR, { recursive: true });
const src = join(BOT_DIR, 'POST.json');
const raw = readFileSync(src, 'utf8');
const parsed = JSON.parse(raw);
if (typeof parsed.url !== 'string' || !parsed.url.includes('/status/')) {
  console.error('POST.json url shape unexpected; gate will refuse until a real post URL is set');
}
copyFileSync(src, join(OUTPUT_DIR, 'POST.json'));
writeFileSync(join(OUTPUT_DIR, 'post.url.txt'), raw.trim() + '\n');
console.log(`POST.json copied to ${OUTPUT_DIR}`);
