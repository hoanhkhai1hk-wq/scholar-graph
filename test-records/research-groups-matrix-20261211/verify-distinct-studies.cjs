const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const { chromium, expect } = require(path.resolve(__dirname, '../../frontend/node_modules/@playwright/test'));
(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, locale: 'zh-CN' });
  try {
    const page = await context.newPage(), base = 'http://127.0.0.1:13849';
    const ids = ['paper-bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697',
      'paper-987545ffb087f1ece898142c403a516baeabeb70ce19089397fac6f7db12c3d4'];
    await page.goto(base + '/groups');
    const created = await page.request.post(base + '/api/workspace/groups', { data: {
      name: '跨研究对照：Attention 与 BERT', paper_ids: ids } });
    assert.equal(created.status(), 201); const group = await created.json();
    const matrix = await (await page.request.get(base + `/api/workspace/groups/${group.id}/matrix`)).json();
    assert.equal(matrix.rows.length, 2); assert.notEqual(matrix.rows[0].paper.title, matrix.rows[1].paper.title);
    let filled = 0, pending = 0;
    for (const row of matrix.rows) for (const cell of Object.values(row.cells)) {
      if (!cell.text) { assert.equal(cell.status, 'pending'); assert.deepEqual(cell.citations, []); pending++; continue; }
      for (const source of cell.citations) {
        assert.equal(source.anchor.paper_id, row.paper.id);
        const c = await (await page.request.get(base + `/api/workspace/papers/${row.paper.id}/evidence/${source.anchor.chunk_id}`)).json();
        assert.ok(c.text.includes(source.quote)); assert.deepEqual(c.bbox, source.location.bbox);
      }
      filled++;
    }
    assert.ok(filled >= 2); assert.equal(filled + pending, 8);
    await page.goto(base + '/groups?group=' + group.id);
    await page.getByRole('tab', { name: '文献矩阵', exact: true }).click();
    await page.getByRole('button', { name: '生成比较矩阵', exact: true }).click();
    await expect(page.locator('.sg-matrix-table tbody tr')).toHaveCount(2);
    await expect(page.locator('.sg-matrix-table')).toContainText('BERT: Pre-training');
    await page.locator('.sg-matrix-scroll').scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(__dirname, 'distinct-study-matrix.png') });
    fs.writeFileSync(path.join(__dirname, 'distinct-study-matrix.json'), JSON.stringify({ passed: true,
      papers: matrix.rows.map(r => ({ id: r.paper.id, title: r.paper.title })), filled, pending, matrix }, null, 2));
    console.log(JSON.stringify({ passed: true, independentStudies: 2, filled, pending }));
  } finally { await context.close(); await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
