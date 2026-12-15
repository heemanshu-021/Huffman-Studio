// test_cdp.mjs
import fs from 'node:fs';

async function test() {
  const versionRes = await fetch('http://localhost:9222/json/list');
  const tabs = await versionRes.json();
  console.log('Open tabs:', tabs.length);
  
  // Create a new tab or use existing
  let tab = tabs[0];
  if (!tab || tab.type !== 'page') {
    const newTabRes = await fetch('http://localhost:9222/json/new?http://localhost:5173/');
    tab = await newTabRes.json();
  }
  
  console.log('Using tab:', tab.id, tab.webSocketDebuggerUrl);
  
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
  console.log('WebSocket connected!');
  
  function send(method, params = {}) {
    return new Promise((res) => {
      const msgId = id++;
      pending.set(msgId, res);
      ws.send(JSON.stringify({ id: msgId, method, params }));
    });
  }

  // Navigate to localhost:5173
  await send('Page.enable');
  await send('Page.navigate', { url: 'http://localhost:5173/' });
  
  // Wait 2 seconds for React to mount and health check to respond
  await new Promise((r) => setTimeout(r, 2500));
  
  // Take screenshot
  const screenshotRes = await send('Page.captureScreenshot', { format: 'png' });
  const buffer = Buffer.from(screenshotRes.result.data, 'base64');
  fs.writeFileSync('/Users/heemanshusingh/Huffman-Studio/presentation/assets/01_dashboard.png', buffer);
  console.log('Dashboard screenshot captured, size:', buffer.length);
  
  ws.close();
}

test().catch(console.error);
