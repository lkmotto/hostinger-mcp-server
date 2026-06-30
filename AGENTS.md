# AGENTS.md for hostinger-mcp-server

## Overview
MCP server that wraps the Hostinger VPS API for managing Docker Compose projects, monitoring VPS resources, and controlling services. Proxies the `hostinger-api-mcp` package through an HTTP health-check wrapper.

## Development

### Setup
```bash
npm install
```

### Run
```bash
node src/server.js
```

### Test
```bash
node --check src/server.js
```

### Lint
```bash
npx eslint .
```

## Deployment
Deployed as a Docker Compose project on Hostinger VPS. Runs on port 8100 with internal MCP on 8101.
