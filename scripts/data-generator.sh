#!/usr/bin/env bash
# Sanitized reconstruction
set -euo pipefail
mkdir -p /var/app/data
while true; do
  printf '%s application heartbeat\n' "$(date -u +%FT%TZ)" >> /var/app/data/app.log
  sleep 30
done
