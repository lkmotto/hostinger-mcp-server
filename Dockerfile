FROM node:26-alpine

# Install hostinger-api-mcp globally
RUN npm install -g hostinger-api-mcp

# Copy proxy wrapper
COPY src/server.js /server.js

# Expose HTTP MCP port
EXPOSE 8100

# Required: API_TOKEN env var must be set at runtime
# Optional: DEBUG=true for verbose logging
ENV DEBUG=false

# Run proxy wrapper (handles GET / probe + proxies to real MCP on 8101)
CMD ["node", "/server.js"]
