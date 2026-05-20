const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({ headless: false });
  const context = await browser.newContext({
    viewport: { width: 1920, height: 1080 }
  });
  const page = await context.newPage();

  const screenshots = [
    { name: '01-homepage', url: 'http://127.0.0.1:5050/', desc: '系统首页' },
    { name: '02-qa-query', url: 'http://127.0.0.1:5050/', desc: '问答查询页' },
    { name: '03-graph-view', url: 'http://127.0.0.1:5050/graph', desc: '知识图谱可视化' },
    { name: '04-neo4j-browser', url: 'http://localhost:7474/', desc: 'Neo4j数据库验证' },
  ];

  const outputDir = path.join(__dirname, 'docs', 'screenshots');

  for (const shot of screenshots) {
    try {
      console.log(`📸 正在截图: ${shot.desc} (${shot.name})`);
      await page.goto(shot.url, { waitUntil: 'networkidle', timeout: 30000 });
      await page.screenshot({
        path: `${outputDir}/${shot.name}.png`,
        fullPage: true
      });
      console.log(`✅ 完成: ${shot.name}.png`);
      await page.waitForTimeout(1000);
    } catch (e) {
      console.log(`❌ 失败: ${shot.name} - ${e.message}`);
    }
  }

  await browser.close();
  console.log('\n🎉 所有截图完成！');
})();
