FROM node:24-alpine

# Install hostinger-api-mcp globally
RUN npm install -g hostinger-api-mcp

# Expose HTTP MCP port
EXPOSE 8100

# Required: API_TOKEN env var must be set at runtime
# Optional: DEBUG=true for verbose logging
ENV DEBUG=false

# Run in HTTP Streamable transport mode — required for Perplexity MCP connector
CMD ["hostinger-api-mcp", "--http", "--host", "0.0.0.0", "--port", "8100"]
