// capture_all_screenshots.mjs
import fs from 'node:fs';
import path from 'node:path';

const ASSETS_DIR = '/Users/heemanshusingh/Huffman-Studio/presentation/assets';

async function run() {
  const listRes = await fetch('http://localhost:9222/json/list');
  const tabs = await listRes.json();
  let tab = tabs.find(t => t.type === 'page');
  if (!tab) {
    const newTabRes = await fetch('http://localhost:9222/json/new?http://localhost:5173/');
    tab = await newTabRes.json();
  }

  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  let id = 1;
  const pending = new Map();

  ws.onmessage = (event) => {
    const msg = JSON.parse(event.data);
    if (msg.id && pending.has(msg.id)) {
      pending.get(msg.id)(msg);
      pending.delete(msg.id);
    }
  };

  await new Promise((res) => (ws.onopen = res));

  function send(method, params = {}) {
    return new Promise((res) => {
      const msgId = id++;
      pending.set(msgId, res);
      ws.send(JSON.stringify({ id: msgId, method, params }));
    });
  }

  async function capture(filename) {
    const res = await send('Page.captureScreenshot', { format: 'png' });
    const buffer = Buffer.from(res.result.data, 'base64');
    const filePath = path.join(ASSETS_DIR, filename);
    fs.writeFileSync(filePath, buffer);
    console.log(`Saved screenshot: ${filename} (${buffer.length} bytes)`);
  }

  async function evaluate(expression) {
    const res = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
    return res.result?.result?.value;
  }

  await send('Page.enable');
  await send('DOM.enable');

  // 1. DASHBOARD
  console.log('Navigating to Dashboard...');
  await send('Page.navigate', { url: 'http://localhost:5173/' });
  await new Promise(r => setTimeout(r, 2500));
  await capture('01_dashboard.png');

  // 2. HOW IT WORKS
  console.log('Navigating to How It Works...');
  await send('Page.navigate', { url: 'http://localhost:5173/how-it-works' });
  await new Promise(r => setTimeout(r, 2000));
  await capture('02_how_it_works.png');

  // 3. TREE VISUALIZER
  console.log('Navigating to Tree Visualizer...');
  await send('Page.navigate', { url: 'http://localhost:5173/visualizer' });
  await new Promise(r => setTimeout(r, 2000));

  // Click "Generate Huffman Tree"
  console.log('Clicking Generate Huffman Tree...');
  await evaluate(`
    (() => {
      const buttons = Array.from(document.querySelectorAll('button'));
      const genBtn = buttons.find(b => b.textContent.includes('Generate Huffman Tree'));
      if (genBtn) genBtn.click();
    })()
  `);
  await new Promise(r => setTimeout(r, 2500));
  await capture('03_tree_visualizer.png');

  // 4. CHARACTER INSPECTOR & FREQUENCY CHART
  console.log('Inspecting symbol in visualizer...');
  await evaluate(`
    (() => {
      window.scrollTo({ top: 800, behavior: 'instant' });
      // Click on a table row or symbol badge
      const rows = Array.from(document.querySelectorAll('tbody tr'));
      if (rows.length > 0) rows[0].click();
    })()
  `);
  await new Promise(r => setTimeout(r, 1500));
  await capture('04_character_inspector.png');

  // 5. COMPRESSOR INPUT
  console.log('Navigating to Compressor...');
  await send('Page.navigate', { url: 'http://localhost:5173/compress' });
  await new Promise(r => setTimeout(r, 2000));

  // Set file input
  const doc = await send('DOM.getDocument');
  const fileNode = await send('DOM.querySelector', {
    nodeId: doc.result.root.nodeId,
    selector: 'input[type="file"]'
  });
  if (fileNode.result?.nodeId) {
    await send('DOM.setFileInputFiles', {
      nodeId: fileNode.result.nodeId,
      files: ['/tmp/compression_showcase.txt']
    });
    console.log('Uploaded file to compressor input');
  }
  await new Promise(r => setTimeout(r, 1500));
  await capture('05_compressor_input.png');

  // 6. COMPRESSION RESULT
  console.log('Triggering compression...');
  await evaluate(`
    (() => {
      const buttons = Array.from(document.querySelectorAll('button'));
      const compBtn = buttons.find(b => b.textContent.includes('Compress to .huf Archive'));
      if (compBtn) compBtn.click();
    })()
  `);
  await new Promise(r => setTimeout(r, 3000));
  await capture('06_compression_result.png');

  // 7. DECOMPRESSOR INPUT
  console.log('Navigating to Decompressor...');
  await send('Page.navigate', { url: 'http://localhost:5173/decompress' });
  await new Promise(r => setTimeout(r, 2000));

  const decompressDoc = await send('DOM.getDocument');
  const decompressFileNode = await send('DOM.querySelector', {
    nodeId: decompressDoc.result.root.nodeId,
    selector: 'input[type="file"]'
  });
  if (decompressFileNode.result?.nodeId) {
    await send('DOM.setFileInputFiles', {
      nodeId: decompressFileNode.result.nodeId,
      files: ['/tmp/compression_showcase.huf']
    });
    console.log('Uploaded archive to decompressor input');
  }
  await new Promise(r => setTimeout(r, 1500));
  await capture('07_decompressor_input.png');

  // 8. DECOMPRESSION RESULT
  console.log('Triggering decompression...');
  await evaluate(`
    (() => {
      const buttons = Array.from(document.querySelectorAll('button'));
      const decompBtn = buttons.find(b => b.textContent.includes('Decompress Archive'));
      if (decompBtn) decompBtn.click();
    })()
  `);
  await new Promise(r => setTimeout(r, 3000));
  await capture('08_decompression_result.png');

  ws.close();
  console.log('All screenshots captured successfully!');
}

run().catch(console.error);
