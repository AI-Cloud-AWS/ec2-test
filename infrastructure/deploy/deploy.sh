#!/bin/bash
# Usage: deploy.sh <registry> <tag>
set -euo pipefail
REGISTRY="$1"
TAG="$2"
export HOME="${HOME:-/root}"
cd /opt/app

REGION=$(echo "$REGISTRY" | cut -d. -f4)
aws ecr get-login-password --region "$REGION" \
  | docker login --username AWS --password-stdin "$REGISTRY"

printf 'REGISTRY=%s\nTAG=%s\n' "$REGISTRY" "$TAG" > .env
docker compose pull
docker compose up -d --wait --remove-orphans
docker image prune -af --filter "until=168h"
