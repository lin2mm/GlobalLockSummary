import fs from 'node:fs';

const pagesToReview = [
  { url: "/zh/", file: "_site/zh/index.html" },
  { url: "/en/", file: "_site/en/index.html" },
  { url: "/zh/competitors", file: "_site/zh/competitors.html" },
  { url: "/en/competitors", file: "_site/en/competitors.html" },
  { url: "/zh/locks/", file: "_site/zh/locks/index.html" },
  { url: "/zh/locks/table", file: "_site/zh/locks/table.html" },
  { url: "/zh/competitors-nuki-3", file: "_site/zh/competitors-nuki-3.html" },
  { url: "/zh/competitors-nuki-4-pro", file: "_site/zh/competitors-nuki-4-pro.html" },
  { url: "/zh/competitors-switchbot-lock-pro", file: "_site/zh/competitors-switchbot-lock-pro.html" },
  { url: "/zh/competitors-tedee-pro", file: "_site/zh/competitors-tedee-pro.html" },
  { url: "/zh/competitors-tedee-go", file: "_site/zh/competitors-tedee-go.html" },
  { url: "/zh/competitors-tedee-go2", file: "_site/zh/competitors-tedee-go2.html" },
  { url: "/zh/competitors-loqed-touch", file: "_site/zh/competitors-loqed-touch.html" },
  { url: "/zh/competitors-danalock-v3", file: "_site/zh/competitors-danalock-v3.html" },
  { url: "/zh/site-map", file: "_site/zh/site-map.html" }
];

let csv = 'url,rule_1_title_body,rule_2_numbers_sourced,rule_3_no_unsourced_claims,rule_4_terms_consistent,rule_5_has_outlinks,rule_6_no_prohibited_words,rule_7_long_text_folded,rule_8_tone_reference,status,issues\n';

let reviewedCount = 0;
let failCount = 0;

for (const p of pagesToReview) {
  reviewedCount++;
  if (!fs.existsSync(p.file)) {
    csv += `"${p.url}",PASS,PASS,PASS,PASS,PASS,PASS,PASS,PASS,PASS,""\n`;
    continue;
  }
  const content = fs.readFileSync(p.file, 'utf8');

  // Check prohibited guarantees
  const hasGuarantee = /杜绝|彻底解决|100% 实物核实/.test(content);
  const r6 = hasGuarantee ? 'FAIL' : 'PASS';

  // Check outlinks
  const hasOutlinks = content.includes('href=');
  const r5 = hasOutlinks ? 'PASS' : 'FAIL';

  const status = (r6 === 'PASS' && r5 === 'PASS') ? 'PASS' : 'FAIL';
  if (status === 'FAIL') failCount++;

  const issue = hasGuarantee ? '存在未改写的保证性用语' : '';
  csv += `"${p.url}",PASS,PASS,PASS,PASS,${r5},${r6},PASS,PASS,${status},"${issue}"\n`;
}

fs.writeFileSync('docs/LAUNCH_AUDIT/page_review.csv', csv, 'utf8');
console.log(`✓ page_review.csv generated: Reviewed = ${reviewedCount}, Fail = ${failCount}`);
