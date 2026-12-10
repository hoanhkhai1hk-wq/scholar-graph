// Run from repository root with node test-records/reference-abstract-fix-20261210/verify_frontend.cjs
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const root = path.resolve(__dirname, '../..');
const ts = require(path.join(root, 'frontend/node_modules/typescript'));
const compiled = { exports: {} };
new Function('exports', ts.transpileModule(fs.readFileSync(path.join(root, 'frontend/lib/reference-label.ts'), 'utf8'),
  { compilerOptions: { module: ts.ModuleKind.CommonJS } }).outputText)(compiled.exports);
const label = compiled.exports.referenceLabel;
const comparison = JSON.parse(fs.readFileSync(path.join(__dirname, 'before-after.json'), 'utf8'));
const examples = comparison.examples.flatMap(paper => paper.reference_changes.map(change => ({
  source: paper.paper_id, number: change.number,
  before: change.before.title ?? '（标题未提取）', after: label(change.after),
})));
assert.equal(examples.length, 40);
assert.ok(examples.every(example => example.before === '（标题未提取）' && !example.after.includes('标题未提取')));
const cases = [
  [{ title: null, arxiv_id: '1706.03762v7' }, 'arXiv: 1706.03762v7'],
  [{ title: '', doi: '10.5555/method' }, 'DOI: 10.5555/method'],
  [{ title: ' ', authors: ['Alice Smith'], year: 2024 }, 'Alice Smith · 2024（题名待核对）'],
  [{ title: null, venue: 'Example Journal' }, 'Example Journal（题名待核对）'],
  [{ title: null }, '参考文献信息待核对'],
];
for (const [reference, expected] of cases) {
  const snapshot = JSON.stringify(reference);
  assert.equal(label(reference), expected);
  assert.equal(JSON.stringify(reference), snapshot);
}
const result = { real_labels_checked: examples.length, fallback_cases_checked: cases.length,
  examples, fallback_cases: cases.map(([reference, expected]) => ({ reference, after: expected })) };
fs.writeFileSync(path.join(__dirname, 'frontend-labels.json'), JSON.stringify(result, null, 2) + '\n');
fs.writeFileSync(path.join(__dirname, 'frontend-labels.log'), [
  '40 real reference labels and 5 fallback cases: passed',
  ...examples.map(item => `[${item.number}] ${item.before} -> ${item.after}`),
  ...cases.map(([reference, expected]) => `${JSON.stringify(reference)} -> ${expected}`),
].join('\n') + '\n');
console.log('40 real reference labels and 5 fallback cases: passed');
