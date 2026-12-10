#!/usr/bin/env bash
# ==============================================================================
# M-Hotel ERP Automated Backup Script (PostgreSQL + Odoo Filestore)
# Đóng gói đồng bộ Database SQL + Filestore ra .zip, tạo SHA-256, đẩy offsite
# và áp dụng chính sách lưu giữ 30 ngày / 30 bản gần nhất.
# ==============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DOCKER_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

if [ -f "${DOCKER_DIR}/.env" ]; then
    set -a
    # shellcheck disable=SC1091
    source "${DOCKER_DIR}/.env"
    set +a
fi

DB_CONTAINER="${POSTGRES_CONTAINER:-m-hotel-db}"
WEB_CONTAINER="${ODOO_CONTAINER:-m-hotel-web}"
DB_USER="${POSTGRES_USER:-odoo}"
DB_NAME="${ODOO_DB_NAME:-mhotel_dev}"

BACKUP_DIR="${DOCKER_DIR}/backups"
OFFSITE_DIR="${OFFSITE_BACKUP_DIR:-${BACKUP_DIR}/offsite}"
RETENTION_COUNT="${RETENTION_COUNT:-30}"
RETENTION_DAYS="${RETENTION_DAYS:-30}"

TS="$(date +'%Y%m%d_%H%M%S')"
ARCHIVE_NAME="mhotel_backup_${TS}.zip"
ARCHIVE_PATH="${BACKUP_DIR}/${ARCHIVE_NAME}"
WORKDIR="$(mktemp -d /tmp/mhotel_backup_XXXXXX)"

cleanup() {
    rm -rf "${WORKDIR}"
}
trap cleanup EXIT

mkdir -p "${BACKUP_DIR}" "${OFFSITE_DIR}"

echo "[$(date '+%Y-%m-%d %H:%M:%S')] [BACKUP] Bắt đầu sao lưu hệ thống M-Hotel (${DB_NAME})..."

# 1. Kiểm tra container đang hoạt động
docker inspect -f '{{.State.Running}}' "${DB_CONTAINER}" | grep -q true || {
    echo "[ERROR] Container DB '${DB_CONTAINER}' chưa chạy!" >&2
    exit 1
}
docker inspect -f '{{.State.Running}}' "${WEB_CONTAINER}" | grep -q true || {
    echo "[ERROR] Container Odoo '${WEB_CONTAINER}' chưa chạy!" >&2
    exit 1
}

# 2. Kết xuất CSDL PostgreSQL
docker exec -i "${DB_CONTAINER}" pg_dump -U "${DB_USER}" --no-owner --no-acl -F p "${DB_NAME}" > "${WORKDIR}/database.sql"
DB_BYTES=$(stat -c%s "${WORKDIR}/database.sql")

# 3. Kết xuất thư mục Filestore từ Odoo container (odoo-data volume)
docker exec -i "${WEB_CONTAINER}" bash -c "mkdir -p '/var/lib/odoo/filestore/${DB_NAME}' && tar -cf - -C /var/lib/odoo/filestore '${DB_NAME}'" > "${WORKDIR}/filestore.tar"
FS_BYTES=$(stat -c%s "${WORKDIR}/filestore.tar")

# 4. Tạo metadata manifest.json
cat > "${WORKDIR}/manifest.json" <<EOF
{
  "system": "M-Hotel ERP (Odoo 19 Community + PostgreSQL 15)",
  "database": "${DB_NAME}",
  "timestamp": "$(date --iso-8601=seconds)",
  "db_container": "${DB_CONTAINER}",
  "web_container": "${WEB_CONTAINER}",
  "database_sql_bytes": ${DB_BYTES},
  "filestore_tar_bytes": ${FS_BYTES}
}
EOF

# 5. Đóng gói nén .zip và tạo mã kiểm tra SHA-256
(cd "${WORKDIR}" && zip -q -9 "${ARCHIVE_PATH}" database.sql filestore.tar manifest.json)
(cd "${BACKUP_DIR}" && sha256sum "${ARCHIVE_NAME}" > "${ARCHIVE_NAME}.sha256")
unzip -tqq "${ARCHIVE_PATH}"

# 6. Lưu trữ ngoại vi (Offsite Mirror / Sync)
cp -f "${ARCHIVE_PATH}" "${OFFSITE_DIR}/${ARCHIVE_NAME}"
cp -f "${ARCHIVE_PATH}.sha256" "${OFFSITE_DIR}/${ARCHIVE_NAME}.sha256"

if [ -n "${OFFSITE_SYNC_CMD:-}" ]; then
    echo "[BACKUP] Đồng bộ ngoại vi qua OFFSITE_SYNC_CMD..."
    eval "${OFFSITE_SYNC_CMD}"
fi

# 7. Chính sách lưu giữ (Retention Policy: tối đa 30 ngày & 30 bản gần nhất)
for DIR in "${BACKUP_DIR}" "${OFFSITE_DIR}"; do
    find "${DIR}" -maxdepth 1 -type f -name 'mhotel_backup_*.zip*' -mtime +"${RETENTION_DAYS}" -delete || true
    mapfile -t OLD_ZIPS < <(ls -1t "${DIR}"/mhotel_backup_*.zip 2>/dev/null | tail -n +$((RETENTION_COUNT + 1)) || true)
    for OLD_FILE in "${OLD_ZIPS[@]}"; do
        rm -f "${OLD_FILE}" "${OLD_FILE}.sha256"
    done
done

ZIP_SIZE=$(du -h "${ARCHIVE_PATH}" | awk '{print $1}')
echo "[$(date '+%Y-%m-%d %H:%M:%S')] [BACKUP] Thành công: ${ARCHIVE_PATH} (${ZIP_SIZE})"
echo "[$(date '+%Y-%m-%d %H:%M:%S')] [OFFSITE] Đã đồng bộ sang: ${OFFSITE_DIR}/${ARCHIVE_NAME}"
