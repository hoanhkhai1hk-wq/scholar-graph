/* Real local PDF / coordinate UI acceptance. No new model inference or cloud mutation. */
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const root = path.resolve(__dirname, '../..');
const { chromium, expect } = require(path.join(root, 'frontend/node_modules/@playwright/test'));
const base = process.env.SG_UI_URL || 'http://127.0.0.1:13649';
const runtime = process.env.SG_UI_RUNTIME_DIR;
assert.ok(runtime, 'Set SG_UI_RUNTIME_DIR to the isolated runtime');
const run = process.env.SG_UI_RUN || 'browser-final';
const output = path.join(__dirname, run);
fs.mkdirSync(output, { recursive: true });
const results = [];
let page;
const shot = name => page.screenshot({ path: path.join(output, name + '.png'), fullPage: false });
async function check(name, body) {
  const started = Date.now();
  try { const details = await body(); results.push({ name, passed: true, seconds: (Date.now() - started) / 1000, details }); }
  catch (error) { results.push({ name, passed: false, error: String(error.stack || error) }); await shot('failure').catch(() => {}); throw error; }
}
async function noOverflow() {
  const size = await page.evaluate(() => ({ viewport: innerWidth, content: document.documentElement.scrollWidth }));
  assert.ok(size.content <= size.viewport + 1, JSON.stringify(size)); return size;
}
function source(paperId) {
  const chunks = JSON.parse(fs.readFileSync(path.join(runtime, 'papers', paperId, 'chunks.json'), 'utf8'));
  const chunk = chunks.find(c => c.bbox && /encoder is composed/i.test(c.text));
  assert.ok(chunk, paperId + ': missing real encoder evidence'); return chunk;
}
async function replayResearchAnswer(paperId) {
  const chunk = source(paperId);
  const answer = { kind: 'research_answer', schema_version: '1.0.0', refused: false,
    paragraphs: [{ text: '编码器由6个相同的层组成。', kind: 'answer', citations: [{
      quote: chunk.text, evidence_id: 'ui-replay-encoder',
      anchor: { paper_id: paperId, page_number: chunk.page_number, chunk_id: chunk.chunk_id, section: chunk.section_path },
      location: { bbox: chunk.bbox, coordinate_system: 'page-normalized-top-left', precision: 'paragraph' },
    }] }], calculations: [] };
  await page.evaluate(({ paperId, answer }) => {
    localStorage.setItem(`sg.reading.${paperId}`, '1');
    localStorage.setItem('sg.reader.assistant', 'open');
    localStorage.setItem(`sg.research.${paperId}`, JSON.stringify([{ question: '编码器由多少层组成？', research: answer }]));
    localStorage.removeItem(`sg.session.${paperId}`);
  }, { paperId, answer });
  return chunk;
}
async function aligned(chunk) {
  const hit = page.locator(`#pdf-page-${chunk.page_number} .sg-pdfpage__hit`);
  await expect(hit).toBeVisible({ timeout: 30000 });
  await expect.poll(async () => hit.evaluate((element, box) => {
    const r = element.getBoundingClientRect(); const stage = element.closest('.sg-pdfpage__stage').getBoundingClientRect();
    return Math.max(Math.abs(r.left - stage.left - stage.width * box[0]), Math.abs(r.top - stage.top - stage.height * box[1]),
      Math.abs(r.width - stage.width * (box[2] - box[0])), Math.abs(r.height - stage.height * (box[3] - box[1])));
  }, chunk.bbox), { timeout: 10000 }).toBeLessThan(2);
  return hit.evaluate(e => ({ left: e.style.left, top: e.style.top, width: e.style.width, height: e.style.height }));
}
async function drag(label, distance) {
  const handle = page.getByRole('separator', { name: label, exact: true });
  const box = await handle.boundingBox(); assert.ok(box);
  await page.mouse.move(box.x + box.width / 2, box.y + Math.min(100, box.height / 2));
  await page.mouse.down(); await page.mouse.move(box.x + box.width / 2 + distance, box.y + Math.min(100, box.height / 2), { steps: 8 }); await page.mouse.up();
}
async function main() {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, locale: 'zh-CN', reducedMotion: 'reduce' });
  page = await context.newPage();
  const errors = [];
  page.on('pageerror', error => errors.push(String(error)));
  await context.tracing.start({ screenshots: true, snapshots: true });
  try {
    await page.goto(base, { waitUntil: 'domcontentloaded' });
    await expect(page.locator('.sg-paper-card').first()).toBeVisible({ timeout: 30000 });
    const response = await page.request.get(base + '/api/workspace/papers?page=1&page_size=100');
    assert.equal(response.status(), 200);
    const library = await response.json();
    await check('1440px紧凑首屏、单工具栏和加宽摘要', async () => {
      assert.equal(await page.getByRole('searchbox', { name: '搜索论文', exact: true }).count(), 1);
      assert.equal(await page.getByRole('link', { name: '上传论文', exact: true }).count(), 1);
      const details = await page.locator('.sg-paper-card').evaluateAll(rows => rows.map(row => row.getBoundingClientRect().bottom));
      const visible = details.filter(bottom => bottom <= 900).length;
      assert.ok(visible >= 6, 'Only ' + visible + ' complete rows on first screen');
      const preview = await page.locator('.sg-library-preview').boundingBox(); assert.ok(preview.width >= 360);
      await noOverflow(); await shot('library-1440-compact'); return { visibleRows: visible, previewWidth: preview.width };
    });
    await check('舒适模式切换并跨刷新保存', async () => {
      const before = await page.locator('.sg-paper-card').first().boundingBox();
      await page.getByRole('button', { name: '舒适', exact: true }).click();
      const after = await page.locator('.sg-paper-card').first().boundingBox(); assert.ok(after.height > before.height + 20);
      await page.reload(); await expect(page.getByRole('button', { name: '舒适', exact: true })).toHaveAttribute('aria-pressed', 'true');
      await shot('library-comfortable'); await page.getByRole('button', { name: '紧凑', exact: true }).click();
      return { compactHeight: before.height, comfortableHeight: after.height };
    });
    await check('摘要收起、恢复和状态保存', async () => {
      const width = (await page.locator('.sg-library-materials').boundingBox()).width;
      await page.getByRole('button', { name: '收起摘要', exact: true }).click(); await expect(page.locator('.sg-library-preview')).toHaveCount(0);
      assert.ok((await page.locator('.sg-library-materials').boundingBox()).width > width + 250);
      await page.reload(); await expect(page.getByRole('button', { name: '展开摘要', exact: true })).toBeVisible();
      await page.getByRole('button', { name: '展开摘要', exact: true }).click(); await expect(page.locator('.sg-library-preview')).toBeVisible();
    });
    await check('真实长英文标题与摘要完整可访问', async () => {
      const longest = [...library.items].filter(v => v.paper.title && v.paper.abstract).sort((a, b) => b.paper.title.length - a.paper.title.length)[0];
      await page.getByRole('searchbox', { name: '搜索论文', exact: true }).fill(longest.paper.title.slice(0, 40));
      await expect(page.locator('.sg-preview-sheet h3')).toHaveText(longest.paper.title, { timeout: 15000 });
      await expect(page.locator('.sg-preview-abstract')).toHaveText(longest.paper.abstract);
      await noOverflow(); await shot('library-long-title');
      await page.getByRole('searchbox', { name: '搜索论文', exact: true }).fill('');
      await expect(page.locator('.sg-paper-card')).toHaveCount(20, { timeout: 15000 });
      return { title: longest.paper.title, characters: longest.paper.title.length, abstractCharacters: longest.paper.abstract.length };
    });
    await check('本机阅读筛选覆盖分页外材料，笔记入口真实预留', async () => {
      const picked = [library.items[0].paper.id, library.items.at(-1).paper.id];
      await page.evaluate(ids => { for (const id of ids) localStorage.setItem(`sg.reading.${id}`, '3'); localStorage.setItem('sg.reading.lastOpened', JSON.stringify(Object.fromEntries(ids.map((id, index) => [id, 1000 + index])))); }, picked);
      const select = page.getByRole('combobox', { name: '阅读状态筛选' });
      await expect(select.locator('option[value="notes"]')).toHaveAttribute('disabled', '');
      assert.equal(await select.locator('option[value="notes"]').evaluate(option => option.disabled), true);
      await select.selectOption('recent'); await expect(page.locator('.sg-paper-card')).toHaveCount(2, { timeout: 15000 });
      const actual = await page.locator('.sg-paper-card').evaluateAll(rows => rows.map(row => row.dataset.paperId));
      assert.deepEqual(new Set(actual), new Set(picked));
      await select.selectOption('unread'); await expect(page.locator('.sg-paper-card')).toHaveCount(library.total - 2, { timeout: 15000 });
      await select.selectOption('all'); await expect(page.locator('.sg-paper-card')).toHaveCount(20, { timeout: 15000 });
      return { total: library.total, recent: 2, unread: library.total - 2, includesOffFirstPage: true };
    });
    await check('更多内管理入口与原有编辑对话框', async () => {
      const row = page.locator('.sg-paper-card').first(); await row.locator('summary').filter({ hasText: /^更多$/ }).click();
      await expect(row.getByRole('link', { name: '针对本篇提问' })).toBeVisible();
      await row.getByRole('button', { name: '编辑论文信息', exact: true }).click(); await expect(page.getByRole('dialog')).toBeVisible();
      await page.getByRole('dialog').getByRole('button', { name: '取消', exact: true }).click(); await expect(page.getByRole('dialog')).not.toBeVisible();
    });
    const nativeId = 'paper-bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697';
    const scanId = 'paper-64094fe169dd4ff454f579e9f197298df1c118c24b71b1f1ca8bb218c9e4801d';
    for (const [kind, id] of [['native', nativeId], ['scan', scanId]]) {
      const chunk = await replayResearchAnswer(id);
      await page.goto(base + '/read/' + id, { waitUntil: 'domcontentloaded' });
      await expect(page.locator('#pdf-page-1 canvas')).toBeVisible({ timeout: 30000 });
      await check(kind + '：目录/参考页签，实际原文引用点击和段落高亮', async () => {
        await page.getByRole('tab', { name: '参考文献', exact: true }).click(); await expect(page.locator('#reader-references-panel')).toBeVisible();
        await expect(page.locator('#reader-outline-panel')).toBeHidden();
        await page.getByRole('tab', { name: '目录', exact: true }).click();
        await page.locator('#research-assistant summary').filter({ hasText: '查看本段原文依据' }).click();
        await page.locator('#research-assistant a.sg-anchor-inline').first().click();
        const region = await aligned(chunk);
        await expect(page.locator('[data-evidence-kind="source"]')).toContainText('段落');
        await expect(page.locator('[data-evidence-kind="human-review"]')).toHaveText('人工核对：未记录');
        await shot(kind + '-highlight'); return { page: chunk.page_number, bbox: chunk.bbox, renderedRegion: region, source: 'Real saved PDF/chunk; research answer is explicit UI-state replay, not fresh model inference' };
      });
      await check(kind + '：分栏拖动、持久化和窗口缩放后高亮对齐', async () => {
        const previous = await page.getByRole('separator', { name: '调整研究助手宽度', exact: true }).getAttribute('aria-valuenow');
        await drag('调整研究助手宽度', -32); await drag('调整目录宽度', 24);
        await aligned(chunk);
        const widths = await page.evaluate(() => ({ assistant: localStorage.getItem('sg.reader.assistantWidth'), outline: localStorage.getItem('sg.reader.outlineWidth') }));
        assert.notEqual(widths.assistant, previous);
        await page.setViewportSize({ width: 1280, height: 900 }); await aligned(chunk); await noOverflow(); await shot(kind + '-1280-highlight');
        await page.setViewportSize({ width: 1440, height: 900 }); await aligned(chunk);
        await page.getByRole('button', { name: '返回刚才位置', exact: true }).click();
        await expect(page.locator('.sg-layout__evidence-feedback')).toContainText('已返回第 1 页');
        assert.equal(new URL(page.url()).searchParams.get('page'), '1');
        await page.reload(); await expect(page.getByRole('separator', { name: '调整研究助手宽度' })).toHaveAttribute('aria-valuenow', widths.assistant);
        await expect(page.getByRole('separator', { name: '调整目录宽度' })).toHaveAttribute('aria-valuenow', widths.outline);
        return widths;
      });
    }
    await check('专注模式、笔记预留和问答输入不丢失', async () => {
      const input = page.getByRole('textbox', { name: '向当前论文提问' });
      const composer = page.locator('#research-assistant textarea'); await composer.fill('保留这条尚未发送的问题');
      await page.getByRole('button', { name: '专注阅读', exact: true }).click(); await expect(page.locator('#research-assistant')).toBeHidden();
      await expect(page.locator('#paper-outline')).toBeHidden();
      await page.getByRole('button', { name: '退出专注阅读', exact: true }).click(); await expect(composer).toHaveValue('保留这条尚未发送的问题');
      await page.getByRole('tab', { name: '证据笔记', exact: true }).click(); await expect(page.locator('#reader-notes-panel')).toContainText('第二批开放');
      await page.getByRole('tab', { name: '问答与证据', exact: true }).click(); await expect(composer).toHaveValue('保留这条尚未发送的问题');
    });
    await check('390px手机原文/助手切换与导航不溢出', async () => {
      await page.setViewportSize({ width: 390, height: 844 });
      const switcher = page.getByRole('group', { name: '阅读区域', exact: true });
      await switcher.getByRole('button', { name: '研究助手', exact: true }).click();
      await page.locator('#research-assistant summary').filter({ hasText: '查看本段原文依据' }).click();
      await page.locator('#research-assistant a.sg-anchor-inline').first().click();
      await aligned(source(scanId));
      await expect(page.locator(`#pdf-page-${source(scanId).page_number}`)).toHaveAttribute('data-rendered', 'true');
      await expect(page.locator('.sg-reader-document')).toBeVisible();
      assert.ok((await page.locator('.sg-reader-document').boundingBox()).width >= 350);
      await noOverflow(); await shot('reader-mobile-source');
      await switcher.getByRole('button', { name: '研究助手', exact: true }).click(); await expect(page.locator('#research-assistant')).toBeVisible();
      await expect(page.locator('.sg-reader-document')).toBeHidden(); await noOverflow(); await shot('reader-mobile-assistant');
      await page.goto(base); await expect(page.locator('.sg-paper-card').first()).toBeVisible(); await noOverflow(); await shot('library-mobile');
      await page.getByRole('button', { name: '菜单', exact: true }).click(); await expect(page.getByRole('dialog', { name: '导航菜单' })).toBeVisible();
      await page.getByRole('button', { name: '关闭导航', exact: true }).click();
    });
    await check('六大模块入口保留且浏览器无脚本异常', async () => {
      await page.setViewportSize({ width: 1440, height: 900 });
      for (const pathname of ['/', '/qa', '/graph', '/retrieval', '/writing']) assert.ok(await page.locator(`header nav a[href="${pathname}"]`).count());
      assert.equal(errors.length, 0, errors.join('\n'));
    });
  } finally {
    fs.writeFileSync(path.join(output, 'acceptance.json'), JSON.stringify({ base, modelCallsPerformed: false, results, pageErrors: errors }, null, 2) + '\n');
    await context.tracing.stop({ path: path.join(output, 'trace.zip') });
    await browser.close();
  }
  console.log(JSON.stringify({ passed: results.filter(r => r.passed).length, failed: results.filter(r => !r.passed).length, output }, null, 2));
}
main().catch(error => { console.error(error); process.exitCode = 1; });
