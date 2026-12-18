#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="213"
SKILL_SLUG="rtl-vendor-sourcing-scorecard"
REPO_URL="https://github.com/vbc-official/rtl-vendor-sourcing-scorecard.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Nhu cầu nguồn hàng" "Nhóm sản phẩm cần tìm, tiêu chuẩn kỹ thuật/chất lượng, sản lượng dự kiến và mức giá mục tiêu."
  printf '  - %s: %s\n' "Hồ sơ pháp lý NCC" "Giấy chứng nhận ĐKDN, thông tin tài khoản ngân hàng, hồ sơ công bố chất lượng/VSATTP/CO-CQ (nếu ngành đặc thù)."
  printf '  - %s: %s\n' "Dữ liệu lịch sử giao nhận" "Tổng số đơn PO đã đặt, số đơn giao đúng hạn/đủ lượng, tỷ lệ hàng lỗi trả về (Defect Rate) trong kỳ."
  printf '  - %s: %s\n' "Điều khoản thương mại" "Giá vốn, công nợ (Net 15/30/45), MOQ, chính sách đổi trả hàng cận date/lỗi và hỗ trợ marketing."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bộ tiêu chí thẩm định và Checklist Onboarding nhà cung cấp mới (Pháp lý - Chất lượng - Năng lực)."
  printf '%s\n' "2. [ ] Mẫu Yêu cầu báo giá (RFQ) so sánh nhiều nhà cung cấp trên cùng một hệ quy chiếu."
  printf '%s\n' "3. [ ] Bảng chấm điểm Nhà cung cấp (Vendor Scorecard) tự động tính điểm và phân hạng A/B/C/D."
  printf '%s\n' "4. [ ] Mẫu Biên bản đánh giá định kỳ và Yêu cầu khắc phục (CAPA) gửi nhà cung cấp."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
