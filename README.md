# Maintainerr Proxy

Stats aggregation proxy for Maintainerr to provide Homepage-compatible API endpoints.

## Usage
```yaml
services:
  maintainerr-proxy:
    image: ghcr.io/lioncitygaming/maintainerr-proxy:latest
    container_name: maintainerr-proxy
    environment:
      - MAINTAINERR_URL=http://maintainerr:6246
    ports:
      - "1114:5000"
    restart: unless-stopped
```

## Endpoints

- `GET /stats` - Returns Maintainerr statistics
- `GET /health` - Health check endpoint

## Example Response (/stats)
```json
{
  "total_rules": 1,
  "active_rules": 1,
  "inactive_rules": 0,
  "total_collections": 1,
  "active_collections": 1,
  "inactive_collections": 0,
  "media_handled": 1121
}
```
