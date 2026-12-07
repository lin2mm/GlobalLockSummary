import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import yaml from 'js-yaml';

const dir = 'content/families';
const files = readdirSync(dir).filter(f => f.endsWith('.yaml') || f.endsWith('.yml'));

let count = 0;
for (const f of files) {
  const content = readFileSync(join(dir, f), 'utf8');
  const doc = yaml.load(content);
  if (doc.measurements) {
    for (const [k, v] of Object.entries(doc.measurements)) {
      if (v && typeof v === 'object' && v.zh && !v.en) {
        console.log(`${f} -> measurements.${k}: ${v.zh}`);
        count++;
      }
    }
  }
}
console.log(`Total measurements missing .en: ${count}`);
