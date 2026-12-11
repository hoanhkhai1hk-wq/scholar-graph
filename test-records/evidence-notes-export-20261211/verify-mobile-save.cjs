const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const { chromium } = require(path.resolve(__dirname, '../../frontend/node_modules/@playwright/test'));
(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  const context = await browser.newContext({ locale: 'zh-CN', viewport: { width: 390, height: 844 } });
  const page = await context.newPage();
  try {
    const id = 'paper-64094fe169dd4ff454f579e9f197298df1c118c24b71b1f1ca8bb218c9e4801d';
    await page.goto('http://127.0.0.1:13749/read/' + id + '?panel=notes');
    const panel = page.locator('#reader-notes-panel');
    await panel.getByRole('button', { name: '编辑个人批注', exact: true }).click();
    const comment = '扫描件也保留实际段落坐标。';
    await panel.getByRole('textbox', { name: '个人批注', exact: true }).fill(comment);
    const updated = page.waitForResponse(r => r.request().method() === 'PATCH' && r.url().includes('/notes/'));
    await panel.getByRole('button', { name: '保存批注', exact: true }).click();
    const response = await updated; assert.equal(response.status(), 200);
    const value = await response.json(); assert.equal(value.annotation, comment);
    await panel.getByRole('button', { name: '编辑个人批注', exact: true }).waitFor();
    await page.reload();
    await panel.getByRole('button', { name: '编辑个人批注', exact: true }).waitFor();
    assert.equal(await panel.locator('.sg-personal-annotation').textContent(), comment);
    await panel.locator('.sg-personal-annotation').scrollIntoViewIfNeeded();
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
    await page.screenshot({ path: path.join(__dirname, 'browser-final/notes-mobile-saved.png') });
    fs.writeFileSync(path.join(__dirname, 'mobile-save-confirmation.json'), JSON.stringify({ passed: true,
      httpStatus: response.status(), savedAfterReload: true, sourceAvailable: value.source_available,
      sourceAnchor: value.source.anchor, humanReview: value.human_review }, null, 2));
    console.log('Mobile save response and persistence confirmed');
  } finally { await context.close(); await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
