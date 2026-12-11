const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const { chromium, expect } = require(path.resolve(__dirname, '../../frontend/node_modules/@playwright/test'));
const base = 'http://127.0.0.1:13849';
const out = path.join(__dirname, process.env.SG_GROUP_RUN || 'browser');
fs.mkdirSync(out, { recursive: true });
(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, locale: 'zh-CN', reducedMotion: 'reduce' });
  const page = await context.newPage(); page.setDefaultTimeout(25000);
  const results = [], errors = []; page.on('pageerror', e => errors.push(String(e)));
  await context.tracing.start({ screenshots: true, snapshots: true, sources: false });
  const native = 'paper-bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697';
  const scan = 'paper-64094fe169dd4ff454f579e9f197298df1c118c24b71b1f1ca8bb218c9e4801d';
  let first, second, matrix, noteId;
  const main = page.locator('.sg-topic-main');
  async function check(name, body) { try { const details = await body(); results.push({ name, passed: true, details }); } catch (e) { results.push({ name, passed: false, error: String(e.stack || e) }); await page.screenshot({ path: path.join(out, 'failure.png') }); throw e; } }
  async function noOverflow() { assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1)); }
  async function shot(name) { await page.screenshot({ path: path.join(out, name + '.png') }); }
  async function create(name) {
    await page.getByRole('button', { name: '新建研究分组', exact: true }).click();
    await page.getByLabel('课题名称', { exact: true }).fill(name);
    await page.getByLabel('课题说明', { exact: true }).fill('用真实原文核对课题材料，缺少证据时保留待核对状态。');
    await page.locator('.sg-group-paper-picker label').filter({ hasText: 'Attention Is All You Need' }).getByRole('checkbox').check();
    await page.locator('.sg-group-paper-picker label').filter({ hasText: scan }).getByRole('checkbox').check();
    const saved = page.waitForResponse(r => r.url().endsWith('/api/workspace/groups') && r.request().method() === 'POST');
    await page.getByRole('button', { name: '保存分组', exact: true }).click();
    const response = await saved; assert.equal(response.status(), 201); const value = await response.json();
    await expect(main.getByRole('heading', { name, exact: true })).toBeVisible(); return value;
  }
  async function choose(name) { await page.locator('.sg-topic-item').filter({ hasText: name }).click(); await expect(main.getByRole('heading', { name, exact: true })).toBeVisible(); }
  async function tab(name) { await main.getByRole('tab', { name, exact: true }).click(); }
  async function noteCount(count) { await expect(main.locator('#group-notes-panel')).toContainText(`共 ${count} 条证据笔记`); }
  async function align(source) {
    const p = source.anchor.page_number, selector = `#pdf-page-${p} .sg-pdfpage__hit`;
    await page.locator(selector).waitFor({ state: 'visible', timeout: 30000 });
    await expect(page.locator(`#pdf-page-${p}`)).toHaveAttribute('data-rendered', 'true');
    const delta = await page.locator(selector).evaluate((e, box) => { const a = e.getBoundingClientRect(), b = e.closest('.sg-pdfpage__stage').getBoundingClientRect(); return Math.max(Math.abs(a.left - b.left - b.width * box[0]), Math.abs(a.top - b.top - b.height * box[1]), Math.abs(a.width - b.width * (box[2] - box[0])), Math.abs(a.height - b.height * (box[3] - box[1]))); }, source.location.bbox);
    assert.ok(delta < 2); return { page: p, maxCssPixelDeviation: delta };
  }
  try {
    await page.goto(base + '/groups');
    await check('空状态真实可用，从界面创建并持久保存课题材料', async () => {
      await expect(page.getByText('还没有课题，先新建一个分组。')).toBeVisible();
      first = await create('低资源机器翻译'); assert.deepEqual(new Set(first.paper_ids), new Set([native, scan]));
      await page.reload(); await expect(main.getByText('已保存 2 篇材料', { exact: true })).toBeVisible();
      await shot('group-materials'); return { groupId: first.id, papers: first.paper_ids };
    });
    await check('课题问题保存，刷新恢复，不需要重新选材料', async () => {
      await main.locator('.sg-group-question-history > summary').click();
      await page.getByLabel('待研究的问题', { exact: true }).fill('编码器由多少层组成？核对原文。');
      await page.getByRole('button', { name: '保存研究问题', exact: true }).click();
      await expect(main.locator('.sg-group-question-history article')).toHaveCount(1);
      await page.reload(); await main.locator('.sg-group-question-history > summary').click();
      await expect(main.locator('.sg-group-question-history')).toContainText('编码器由多少层组成？核对原文。');
    });
    await check('分组内实际使用既有摘录问答链，问题进入本组会话', async () => {
      await page.getByLabel('研究问题', { exact: true }).fill('How many layers does the encoder have?');
      const stream = page.waitForResponse(r => r.url().includes('/messages/stream'));
      await page.getByRole('button', { name: '发送', exact: true }).click();
      const response = await stream; assert.equal(response.status(), 200);
      await expect(page.getByRole('button', { name: '发送', exact: true })).toBeVisible({ timeout: 60000 });
      const questions = await (await page.request.get(base + `/api/workspace/groups/${first.id}/questions`)).json();
      assert.equal(questions.total, 2); assert.ok(questions.items.some(q => q.text.includes('How many')));
      await shot('group-question'); return { streamStatus: response.status(), questionsSaved: questions.total, mode: 'existing_extractive_no_model' };
    });
    await check('比较矩阵的每个非空单元格都与实际原文逐字对应', async () => {
      await tab('文献矩阵'); const response = page.waitForResponse(r => r.url().endsWith(`/groups/${first.id}/matrix`));
      await page.getByRole('button', { name: '生成比较矩阵', exact: true }).click();
      matrix = await (await response).json(); assert.equal(matrix.rows.length, 2);
      let filled = 0, pending = 0;
      for (const row of matrix.rows) for (const cell of Object.values(row.cells)) {
        if (!cell.text) { assert.equal(cell.status, 'pending'); assert.deepEqual(cell.citations, []); pending++; continue; }
        assert.equal(cell.status, 'source_excerpt'); assert.equal(cell.text, cell.citations[0].quote);
        for (const s of cell.citations) { const a = s.anchor; const evidence = await page.request.get(base + `/api/workspace/papers/${a.paper_id}/evidence/${a.chunk_id}`); assert.equal(evidence.status(), 200); const chunk = await evidence.json(); assert.ok(chunk.text.includes(s.quote)); assert.deepEqual(chunk.bbox, s.location.bbox); }
        filled++;
      }
      assert.ok(filled > 0); assert.equal(filled + pending, 8);
      await expect(main.locator('.sg-matrix-table tbody tr')).toHaveCount(2); await noOverflow(); await shot('comparison-matrix');
      fs.writeFileSync(path.join(out, 'matrix.json'), JSON.stringify(matrix, null, 2)); return { filled, pending, total: 8 };
    });
    await check('矩阵收藏依据自动归入当前分组，原文与批注分开保存', async () => {
      const cell = main.locator('.sg-matrix-table tbody tr').first().locator('td[data-status="source_excerpt"]').first();
      await cell.locator('summary').click();
      const save = page.waitForResponse(r => r.url().endsWith('/api/workspace/notes') && r.request().method() === 'POST');
      await cell.getByRole('button', { name: '收藏原文依据', exact: true }).click(); const response = await save; assert.ok([200,201].includes(response.status()));
      const saved = await response.json(); noteId = saved.note.id; assert.equal(saved.note.human_review, 'unrecorded');
      await tab('证据笔记'); await noteCount(1); await expect(main.getByText('个人批注（个人判断）', { exact: true })).toBeVisible();
      await shot('group-notes'); return { noteId, source: saved.note.source.anchor };
    });
    await check('两个课题使用相同论文时，问题与笔记不会串组', async () => {
      second = await create('对照课题'); await main.locator('.sg-group-question-history > summary').click();
      await expect(main.locator('.sg-group-question-history article')).toHaveCount(0);
      await expect(main.locator('.sg-chat__question')).toHaveCount(0);
      await tab('证据笔记'); await noteCount(0);
      const a = await (await page.request.post(base + `/api/workspace/groups/${first.id}/session`, { data: {} })).json();
      const b = await (await page.request.post(base + `/api/workspace/groups/${second.id}/session`, { data: {} })).json();
      assert.notEqual(a.id, b.id); return { firstSession: a.id, secondSession: b.id };
    });
    await check('已有笔记可收录，移出本组保留原笔记和另一课题关联', async () => {
      await page.getByRole('button', { name: '收录已有证据笔记', exact: true }).click();
      await page.getByLabel('可加入的笔记', { exact: true }).selectOption(noteId); await page.getByRole('button', { name: '加入本组', exact: true }).click(); await noteCount(1);
      await page.getByRole('button', { name: '从本组移除（保留原笔记）', exact: true }).click(); await noteCount(0);
      await choose('低资源机器翻译'); await tab('证据笔记'); await noteCount(1);
    });
    await check('所有矩阵链接可用，原生及扫描件实际回到段落高亮', async () => {
      const positions = [];
      for (const row of matrix.rows) {
        const source = Object.values(row.cells).find(c => c.text).citations[0];
        await page.goto(base + `/groups?group=${first.id}`); await expect(main.getByRole('heading', { name: '低资源机器翻译', exact: true })).toBeVisible(); await tab('文献矩阵');
        await page.getByRole('button', { name: '生成比较矩阵', exact: true }).click();
        const tr = main.locator('.sg-matrix-table tbody tr').nth(row.paper.id === native ? 0 : 1); const cell = tr.locator('td[data-status="source_excerpt"]').first();
        await cell.locator('summary').click(); await cell.locator('a.sg-anchor-inline').click();
        positions.push(await align(source)); await shot(row.paper.id === native ? 'matrix-native-source' : 'matrix-scan-source');
      }
      return positions;
    });
    await check('手机分组、笔记和矩阵可操作，横向滚动限于矩阵区域', async () => {
      await page.setViewportSize({ width: 390, height: 844 }); await page.goto(base + `/groups?group=${first.id}`);
      await expect(main.getByRole('heading', { name: '低资源机器翻译', exact: true })).toBeVisible(); await tab('证据笔记'); await noteCount(1); await noOverflow(); await shot('groups-mobile-notes');
      await tab('文献矩阵'); await page.getByRole('button', { name: '生成比较矩阵', exact: true }).click(); await expect(main.locator('.sg-matrix-table tbody tr')).toHaveCount(2); await noOverflow();
      const scroll = main.getByRole('region', { name: '文献比较表格，可横向滚动', exact: true });
      assert.ok(await scroll.evaluate(e => e.scrollWidth > e.clientWidth)); await scroll.evaluate(e => e.scrollLeft = 500); assert.ok(await scroll.evaluate(e => e.scrollLeft > 0)); await shot('groups-mobile-matrix');
    });
    await check('课题入口与原有问答共存，浏览器无脚本异常', async () => {
      await page.setViewportSize({ width: 1440, height: 900 }); await page.goto(base + '/qa');
      await expect(page.getByRole('link', { name: '研究分组与文献矩阵', exact: true })).toBeVisible();
      assert.deepEqual(errors, []); return { pageErrors: errors };
    });
  } finally {
    fs.writeFileSync(path.join(out, 'acceptance.json'), JSON.stringify({ base, modelCallsPerformed: false, results, errors }, null, 2));
    await context.tracing.stop({ path: path.join(out, 'trace.zip') }); await context.close(); await browser.close();
  }
  console.log(JSON.stringify({ passed: results.filter(r => r.passed).length, failed: results.filter(r => !r.passed).length }, null, 2));
})().catch(error => { console.error(error); process.exitCode = 1; });
