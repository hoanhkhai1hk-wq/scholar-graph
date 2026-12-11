async (page) => {
  const fs = await import('node:fs');
  const assert = (await import('node:assert/strict')).default;
  const out = 'D:/AI_Workspace/Tasks/scholar-graph/test-records/evidence-notes-export-20261211/' + (process.env.SG_NOTES_RUN || 'browser');
  const runtime = 'D:/AI_Workspace/Temp/scholar-graph-notes-20261211-fzu39j96/runtime';
  fs.mkdirSync(out, { recursive: true });
  const base = 'http://127.0.0.1:13749';
  const results = [], errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  page.setDefaultTimeout(20000);
  await page.context().tracing.start({ screenshots: true, snapshots: true, sources: false });
  const native = 'paper-bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697';
  const scan = 'paper-64094fe169dd4ff454f579e9f197298df1c118c24b71b1f1ca8bb218c9e4801d';
  const chunks = id => JSON.parse(fs.readFileSync(runtime + '/papers/' + id + '/chunks.json', 'utf8'));
  const source = id => chunks(id).find(c => c.bbox && /encoder is composed/i.test(c.text));
  async function check(name, work) {
    try { const details = await work(); results.push({ name, passed: true, details }); }
    catch (e) { results.push({ name, passed: false, error: String(e.stack || e) }); await page.screenshot({ path: out + '/failure.png' }); throw e; }
  }
  async function text(locator, expected) {
    await locator.waitFor({ state: 'visible' });
    await page.waitForFunction(({ selector, expected }) => document.querySelector(selector)?.textContent?.includes(expected), { selector: locator === panel ? '#reader-notes-panel' : '.sg-chat', expected });
  }
  const panel = page.locator('#reader-notes-panel');
  async function seed(id) {
    const c = source(id); assert.ok(c);
    await page.evaluate(({ id, c }) => {
      localStorage.setItem('sg.reader.assistant', 'open');
      localStorage.setItem('sg.reading.' + id, '1');
      localStorage.setItem('sg.research.' + id, JSON.stringify([{ question: '编码器由多少层组成？', research: {
        kind: 'research_answer', schema_version: '1.0.0', refused: false,
        paragraphs: [{ text: '编码器由6个相同的层组成。', kind: 'answer', citations: [{ quote: c.text, evidence_id: 'ui-replay-real-source',
          anchor: { paper_id: id, page_number: c.page_number, chunk_id: c.chunk_id, section: c.section_path },
          location: { bbox: c.bbox, coordinate_system: 'page-normalized-top-left', precision: 'paragraph' } }] }], calculations: [],
      } }]));
    }, { id, c });
  }
  async function collect(id) {
    await seed(id); await page.goto(base + '/read/' + id);
    const summary = page.locator('#research-assistant summary').filter({ hasText: '查看本段原文依据' }).first();
    await summary.click();
    const response = page.waitForResponse(r => r.url().endsWith('/api/workspace/notes') && r.request().method() === 'POST');
    await page.getByRole('button', { name: '收藏原文依据', exact: true }).click();
    const saved = await response; assert.ok([200, 201].includes(saved.status()));
    const value = await saved.json();
    assert.equal(value.note.source.quote, source(id).text);
    await page.getByRole('link', { name: '查看证据笔记', exact: true }).click();
    await panel.waitFor({ state: 'visible' });
    await panel.locator('[data-note-id="' + value.note.id + '"]').waitFor();
    return value;
  }
  async function aligned(id) {
    const c = source(id), hit = page.locator('#pdf-page-' + c.page_number + ' .sg-pdfpage__hit');
    await hit.waitFor({ state: 'visible', timeout: 30000 });
    await page.waitForFunction(n => document.getElementById('pdf-page-' + n)?.dataset.rendered === 'true', c.page_number);
    const delta = await hit.evaluate((e, box) => {
      const a = e.getBoundingClientRect(), b = e.closest('.sg-pdfpage__stage').getBoundingClientRect();
      return Math.max(Math.abs(a.left - b.left - b.width * box[0]), Math.abs(a.top - b.top - b.height * box[1]),
        Math.abs(a.width - b.width * (box[2] - box[0])), Math.abs(a.height - b.height * (box[3] - box[1])));
    }, c.bbox);
    assert.ok(delta < 2, String(delta)); return { page: c.page_number, deviationCssPixels: delta };
  }
  let first;
  try {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(base); await page.locator('.sg-paper-card').first().waitFor();
    await check('真实空状态，不生成虚构笔记', async () => {
      await page.goto(base + '/read/' + native + '?panel=notes'); await text(panel, '共 0 条证据笔记');
      await page.screenshot({ path: out + '/notes-empty.png' });
    });
    await check('从回答依据实际收藏，并打开笔记面板', async () => {
      first = await collect(native);
      assert.equal(first.note.source_available, true); assert.equal(first.note.human_review, 'unrecorded');
      return { id: first.note.id, anchor: first.note.source.anchor, freshModelInference: false };
    });
    await check('编辑个人批注，原文依据不变，刷新后仍保存', async () => {
      await panel.getByRole('button', { name: '编辑个人批注', exact: true }).click();
      await panel.getByRole('textbox', { name: '个人批注', exact: true }).fill('我的判断：6层是本文配置，不能直接推广为所有 Transformer 的固定层数。');
      const update = page.waitForResponse(r => r.request().method() === 'PATCH' && r.url().includes('/notes/'));
      await panel.getByRole('button', { name: '保存批注', exact: true }).click();
      const response = await update; assert.equal(response.status(), 200);
      const edited = await response.json(); assert.deepEqual(edited.source, first.note.source);
      await page.reload(); await text(panel, '我的判断：6层是本文配置');
      await page.waitForFunction(() => document.querySelector('.sg-pdfpage[data-rendered="true"]'));
      await panel.locator('.sg-personal-annotation').scrollIntoViewIfNeeded();
      await page.screenshot({ path: out + '/notes-native-comment.png' });
    });
    await check('重复收藏保留已有个人批注，不重复生成笔记', async () => {
      const value = await collect(native); assert.equal(value.already_saved, true);
      assert.ok(value.note.annotation.startsWith('我的判断')); await text(panel, '共 1 条证据笔记');
    });
    await check('从笔记回到原生 PDF 段落，缩放后仍对齐', async () => {
      await panel.locator('a.sg-anchor-inline').first().click(); const result = await aligned(native);
      await page.setViewportSize({ width: 1280, height: 900 }); await aligned(native);
      await page.setViewportSize({ width: 1440, height: 900 }); await aligned(native);
      await page.screenshot({ path: out + '/notes-native-source.png' }); return result;
    });
    await check('扫描件依据收藏、真实原件段落回源', async () => {
      await collect(scan); await panel.locator('a.sg-anchor-inline').first().click();
      const result = await aligned(scan); await page.screenshot({ path: out + '/notes-scan-source.png' }); return result;
    });
    await check('按论文和时间查看，不局限当前论文', async () => {
      await panel.getByLabel('笔记论文筛选', { exact: true }).selectOption(''); await text(panel, '共 2 条证据笔记');
      await panel.getByLabel('笔记排序', { exact: true }).selectOption('oldest');
      await page.waitForFunction(id => document.querySelector('#reader-notes-panel .sg-evidence-note')?.getAttribute('data-note-id') === id, first.note.id);
      await panel.getByLabel('笔记论文筛选', { exact: true }).selectOption(native); await text(panel, '共 1 条证据笔记');
      await panel.getByLabel('笔记论文筛选', { exact: true }).selectOption(''); await text(panel, '共 2 条证据笔记');
    });
    await check('三种格式从界面真实下载，Markdown 保留两个回源链接', async () => {
      const files = {};
      for (const [kind, suffix] of [['markdown', 'md'], ['bibtex', 'bib'], ['ris', 'ris']]) {
        await panel.getByLabel('笔记导出格式', { exact: true }).selectOption(kind);
        const download = page.waitForEvent('download'); await panel.getByRole('button', { name: '导出', exact: true }).click();
        const file = await download; const target = out + '/notes.' + suffix; await file.saveAs(target);
        files[kind] = { filename: file.suggestedFilename(), bytes: fs.statSync(target).size };
        assert.ok(files[kind].bytes > 0);
      }
      const md = fs.readFileSync(out + '/notes.md', 'utf8');
      const links = [...md.matchAll(/\]\(<(http[^>]+)>\)/g)].map(m => m[1]);
      assert.equal(links.length, 2); assert.ok(md.includes('### 个人批注（个人判断）'));
      fs.writeFileSync(out + '/markdown-links.json', JSON.stringify(links, null, 2)); return files;
    });
    await check('导出的每条 Markdown 链接重新打开真实原件', async () => {
      const links = JSON.parse(fs.readFileSync(out + '/markdown-links.json', 'utf8'));
      const checked = [];
      for (const url of links) {
        await page.goto(url); const id = new URL(url).pathname.split('/').pop();
        checked.push(await aligned(id));
      }
      return checked;
    });
    await check('手机笔记可编辑、可回源且不横向溢出', async () => {
      await page.setViewportSize({ width: 390, height: 844 });
      await page.goto(base + '/read/' + scan + '?panel=notes'); await text(panel, '共 1 条证据笔记');
      await panel.getByRole('button', { name: '编辑个人批注', exact: true }).click();
      await panel.getByRole('textbox', { name: '个人批注', exact: true }).fill('扫描件也保留实际段落坐标。');
      const saved = page.waitForResponse(r => r.request().method() === 'PATCH' && r.url().includes('/notes/'));
      await panel.getByRole('button', { name: '保存批注', exact: true }).click();
      assert.equal((await saved).status(), 200);
      await panel.getByRole('button', { name: '编辑个人批注', exact: true }).waitFor();
      await text(panel, '扫描件也保留实际段落坐标。');
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      await page.screenshot({ path: out + '/notes-mobile.png' });
      await panel.locator('a.sg-anchor-inline').first().click(); await aligned(scan);
      assert.ok(await page.locator('.sg-reader-document').isVisible());
      await page.screenshot({ path: out + '/notes-mobile-source.png' });
    });
    await check('论文库已做笔记筛选读取真实保存结果', async () => {
      await page.setViewportSize({ width: 1440, height: 900 }); await page.goto(base);
      await page.getByLabel('阅读状态筛选', { exact: true }).selectOption('notes');
      await page.waitForFunction(() => document.querySelectorAll('.sg-paper-card').length === 2);
      await page.screenshot({ path: out + '/library-notes-filter.png' });
    });
    await check('伪造引用被后端拦截，浏览器无脚本异常', async () => {
      const rejected = await page.evaluate(async id => {
        const r = await fetch('/api/workspace/notes', { method: 'POST', headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ paper_id: id, chunk_id: 'does-not-exist', page_number: 1, quote: 'invented' }) });
        return r.status;
      }, native);
      assert.equal(rejected, 422); assert.deepEqual(errors, []); return { rejectedStatus: rejected, pageErrors: errors };
    });
  } finally {
    fs.writeFileSync(out + '/acceptance.json', JSON.stringify({ base, modelCallsPerformed: false, results, errors }, null, 2));
    await page.context().tracing.stop({ path: out + '/trace.zip' });
  }
  return { passed: results.filter(r => r.passed).length, failed: results.filter(r => !r.passed).length, evidence: out };
}
