const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require(path.resolve(__dirname, '../../frontend/node_modules/@playwright/test'));
(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  const context = await browser.newContext({ viewport: { width: 390, height: 844 }, locale: 'zh-CN' });
  const page = await context.newPage();
  try {
    const report = JSON.parse(fs.readFileSync(path.join(__dirname, 'browser-layout-final/acceptance.json'), 'utf8'));
    const id = report.results[0].details.groupId;
    await page.goto('http://127.0.0.1:13849/groups?group=' + id);
    await page.getByRole('tab', { name: '文献矩阵', exact: true }).click();
    await page.getByRole('button', { name: '生成比较矩阵', exact: true }).click();
    await page.locator('.sg-matrix-table tbody tr').first().waitFor();
    await page.locator('.sg-matrix-scroll').scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(__dirname, 'browser-layout-final/mobile-matrix-detail.png') });
    await page.getByRole('tab', { name: '证据笔记', exact: true }).click();
    await page.locator('.sg-evidence-note').first().waitFor();
    await page.locator('.sg-evidence-note').first().scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(__dirname, 'browser-layout-final/mobile-note-detail.png') });
  } finally { await context.close(); await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
