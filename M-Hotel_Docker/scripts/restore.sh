#!/usr/bin/env bash
# ==============================================================================
# M-Hotel ERP Disaster Recovery & Restore Script (PostgreSQL + Odoo Filestore)
# Hỗ trợ:
#   ./scripts/restore.sh --latest                 -> Khôi phục bản mới nhất vào DB chính
#   ./scripts/restore.sh --latest --verify        -> Diễn tập phục hồi vào DB kiểm chứng (an toàn, không gián đoạn web)
#   ./scripts/restore.sh <backup.zip> [--verify]  -> Khôi phục từ file chỉ định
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
TARGET_DB="${ODOO_DB_NAME:-mhotel_dev}"
BACKUP_DIR="${DOCKER_DIR}/backups"

ARCHIVE_PATH=""
VERIFY_ONLY=false

while [[ $# -gt 0 ]]; do
    case "$1" in
        --latest)
            ARCHIVE_PATH="$(ls -1t "${BACKUP_DIR}"/mhotel_backup_*.zip 2>/dev/null | head -n 1 || true)"
            shift
            ;;
        --verify)
            VERIFY_ONLY=true
            shift
            ;;
        --target-db)
            TARGET_DB="$2"
            shift 2
            ;;
        *)
            ARCHIVE_PATH="$1"
            shift
            ;;
    esac
done

if [ -z "${ARCHIVE_PATH}" ] || [ ! -f "${ARCHIVE_PATH}" ]; then
    echo "[ERROR] Không tìm thấy file backup! Dùng: $0 --latest [--verify] hoặc truyền đường dẫn file .zip" >&2
    exit 1
fi

# 1. Xác minh toàn vẹn SHA-256 & cấu trúc ZIP
if [ -f "${ARCHIVE_PATH}.sha256" ]; then
    (cd "$(dirname "${ARCHIVE_PATH}")" && sha256sum -c "$(basename "${ARCHIVE_PATH}").sha256")
fi
unzip -tqq "${ARCHIVE_PATH}"

WORKDIR="$(mktemp -d /tmp/mhotel_restore_XXXXXX)"
cleanup() {
    rm -rf "${WORKDIR}"
}
trap cleanup EXIT

unzip -q "${ARCHIVE_PATH}" -d "${WORKDIR}"
[ -f "${WORKDIR}/database.sql" ] && [ -f "${WORKDIR}/filestore.tar" ] || {
    echo "[ERROR] Gói backup thiếu database.sql hoặc filestore.tar!" >&2
    exit 1
}

if [ "${VERIFY_ONLY}" = true ]; then
    VERIFY_DB="mhotel_restore_verify"
    echo "[RESTORE-VERIFY] Diễn tập phục hồi từ $(basename "${ARCHIVE_PATH}") vào DB tạm '${VERIFY_DB}'..."
    docker exec -i "${DB_CONTAINER}" psql -U "${DB_USER}" -d postgres -v ON_ERROR_STOP=1 <<EOF
SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = '${VERIFY_DB}' AND pid <> pg_backend_pid();
DROP DATABASE IF EXISTS "${VERIFY_DB}";
CREATE DATABASE "${VERIFY_DB}" WITH TEMPLATE template0 ENCODING 'UTF8';
EOF
    docker exec -i "${DB_CONTAINER}" psql -U "${DB_USER}" -d "${VERIFY_DB}" -q -v ON_ERROR_STOP=1 < "${WORKDIR}/database.sql" >/dev/null
    docker exec -i "${DB_CONTAINER}" psql -U "${DB_USER}" -d "${VERIFY_DB}" -c "
SELECT (SELECT count(*) FROM hotel_room WHERE active=true) AS active_rooms,
       (SELECT count(*) FROM hotel_booking) AS bookings,
       (SELECT count(*) FROM res_users WHERE active=true) AS active_users,
       (SELECT count(*) FROM hotel_audit_log) AS audit_logs;
"
    tar -tf "${WORKDIR}/filestore.tar" >/dev/null
    docker exec -i "${DB_CONTAINER}" psql -U "${DB_USER}" -d postgres -c "DROP DATABASE IF EXISTS \"${VERIFY_DB}\";" >/dev/null
    echo "[RESTORE-VERIFY] PASS: Gói sao lưu toàn vẹn và phục hồi thành công 100%!"
    exit 0
fi

echo "[RESTORE] Bắt đầu khôi phục sự cố vào DB '${TARGET_DB}' từ $(basename "${ARCHIVE_PATH}")..."
docker stop "${WEB_CONTAINER}" >/dev/null || true

docker exec -i "${DB_CONTAINER}" psql -U "${DB_USER}" -d postgres -v ON_ERROR_STOP=1 <<EOF
SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = '${TARGET_DB}' AND pid <> pg_backend_pid();
DROP DATABASE IF EXISTS "${TARGET_DB}";
CREATE DATABASE "${TARGET_DB}" WITH TEMPLATE template0 ENCODING 'UTF8';
EOF

docker exec -i "${DB_CONTAINER}" psql -U "${DB_USER}" -d "${TARGET_DB}" -q -v ON_ERROR_STOP=1 < "${WORKDIR}/database.sql" >/dev/null

docker start "${WEB_CONTAINER}" >/dev/null
docker exec -i "${WEB_CONTAINER}" bash -c "rm -rf '/var/lib/odoo/filestore/${TARGET_DB}' && mkdir -p /var/lib/odoo/filestore && tar -xf - -C /var/lib/odoo/filestore" < "${WORKDIR}/filestore.tar"
docker restart "${WEB_CONTAINER}" >/dev/null

echo "[RESTORE] Đang chờ Odoo khởi động lại..."
for _ in $(seq 1 30); do
    if curl -s -o /dev/null http://localhost:8069/web/login; then
        echo "[RESTORE] Khôi phục hoàn tất! Hệ thống đã sẵn sàng tại http://localhost:8069"
        exit 0
    fi
    sleep 1
done

echo "[WARN] Đã khôi phục dữ liệu xong nhưng chưa thấy HTTP 8069 phản hồi sau 30s; kiểm tra 'docker compose logs web'." >&2
exit 1
