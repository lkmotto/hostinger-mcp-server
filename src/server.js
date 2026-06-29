#!/usr/bin/env node
// Wrapper: starts hostinger-api-mcp on port 8101,
// then exposes port 8100 with GET / -> 200 and proxies all other traffic.
const { spawn } = require('child_process');
const http = require('http');

const MCP_PORT = 8101;
const LISTEN_PORT = parseInt(process.env.PORT || '8100', 10);

// Start the real MCP server on internal port
const mcp = spawn('hostinger-api-mcp', ['--http', '--host', '127.0.0.1', '--port', String(MCP_PORT)], {
  stdio: 'inherit',
  env: process.env,
});
mcp.on('error', (err) => { console.error('MCP spawn error:', err); process.exit(1); });
mcp.on('exit', (code) => { console.log('MCP exited', code); process.exit(code || 0); });

// Wait for MCP to be ready, then start proxy
function waitForMcp(retries, cb) {
  const req = http.request({ host: '127.0.0.1', port: MCP_PORT, path: '/health', method: 'GET' }, (res) => {
    cb();
  });
  req.on('error', () => {
    if (retries > 0) setTimeout(() => waitForMcp(retries - 1, cb), 500);
    else { console.error('MCP not ready'); cb(); }
  });
  req.end();
}

waitForMcp(20, () => {
  const proxy = http.createServer((req, res) => {
    // Handle GET / with 200 so Perplexity connector probe succeeds
    if (req.method === 'GET' && (req.url === '/' || req.url === '')) {
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ status: 'ok', server: 'hostinger-mcp' }));
      return;
    }
    // Proxy everything else to the real MCP server
    const options = {
      host: '127.0.0.1',
      port: MCP_PORT,
      path: req.url,
      method: req.method,
      headers: req.headers,
    };
    const proxyReq = http.request(options, (proxyRes) => {
      res.writeHead(proxyRes.statusCode, proxyRes.headers);
      proxyRes.pipe(res, { end: true });
    });
    proxyReq.on('error', (err) => {
      console.error('Proxy error:', err);
      res.writeHead(502);
      res.end('Bad Gateway');
    });
    req.pipe(proxyReq, { end: true });
  });

  proxy.listen(LISTEN_PORT, '0.0.0.0', () => {
    console.log(`[INFO] Proxy listening on http://0.0.0.0:${LISTEN_PORT} -> MCP on ${MCP_PORT}`);
  });
});
