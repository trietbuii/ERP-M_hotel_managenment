#!/usr/bin/env bash
# Cài đặt lịch chạy tự động backup mỗi ngày lúc 02:00 sáng vào crontab người dùng
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DOCKER_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
mkdir -p "${DOCKER_DIR}/backups"

CRON_JOB="0 2 * * * ${SCRIPT_DIR}/backup.sh >> ${DOCKER_DIR}/backups/cron.log 2>&1"
EXISTING="$(crontab -l 2>/dev/null || true)"

if echo "${EXISTING}" | grep -Fq "${SCRIPT_DIR}/backup.sh"; then
    echo "[CRON] Lịch backup 02:00 sáng đã được cài đặt trước đó."
else
    {
        if [ -n "${EXISTING}" ]; then
            echo "${EXISTING}"
        fi
        echo "${CRON_JOB}"
    } | crontab -
    echo "[CRON] Đã cài đặt lịch sao lưu tự động lúc 02:00 hàng ngày:"
fi

crontab -l
