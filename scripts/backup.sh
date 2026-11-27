#!/usr/bin/env bash
# Sanitized reconstruction
set -euo pipefail
umask 077
: "${BACKUP_BUCKET:?Set BACKUP_BUCKET}"
archive=$(mktemp --suffix=.tar.gz)
trap 'rm -f "$archive"' EXIT
tar -czf "$archive" -C /var/app data
aws s3 cp "$archive" "s3://$BACKUP_BUCKET/backups/backup-$(date -u +%Y%m%dT%H%M%SZ).tar.gz"
printf '%s backup uploaded\n' "$(date -u +%FT%TZ)" >> /var/log/backup.log
