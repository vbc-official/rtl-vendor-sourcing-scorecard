#!/usr/bin/env python3
"""Python runner and input validator for rtl-vendor-sourcing-scorecard."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "213",
  "slug": "rtl-vendor-sourcing-scorecard",
  "title": "Tìm kiếm, đánh giá và chấm điểm nhà cung cấp hàng hóa định kỳ",
  "description": "Xây dựng quy trình tìm kiếm (Sourcing), thẩm định năng lực (Onboarding) và bảng chấm điểm nhà cung cấp (Vendor Scorecard) định kỳ theo các tiêu chí Giá, Chất lượng, Giao hàng đúng hạn và Dịch vụ hỗ trợ.",
  "category": "Bán lẻ, POS, Kho vận & Chuỗi cung ứng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Nhu cầu nguồn hàng",
      "detail": "Nhóm sản phẩm cần tìm, tiêu chuẩn kỹ thuật/chất lượng, sản lượng dự kiến và mức giá mục tiêu."
    },
    {
      "field": "Hồ sơ pháp lý NCC",
      "detail": "Giấy chứng nhận ĐKDN, thông tin tài khoản ngân hàng, hồ sơ công bố chất lượng/VSATTP/CO-CQ (nếu ngành đặc thù)."
    },
    {
      "field": "Dữ liệu lịch sử giao nhận",
      "detail": "Tổng số đơn PO đã đặt, số đơn giao đúng hạn/đủ lượng, tỷ lệ hàng lỗi trả về (Defect Rate) trong kỳ."
    },
    {
      "field": "Điều khoản thương mại",
      "detail": "Giá vốn, công nợ (Net 15/30/45), MOQ, chính sách đổi trả hàng cận date/lỗi và hỗ trợ marketing."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Tìm kiếm và sàng lọc sơ bộ (Sourcing & RFI)",
      "actions": [
        "Tìm kiếm danh sách nhà cung cấp tiềm năng từ hội chợ, sàn B2B, danh bạ ngành hoặc giới thiệu; gửi Yêu cầu thông tin (RFI) và Yêu cầu báo giá (RFQ) tối thiểu 3 NCC.",
        "Sàng lọc sơ bộ năng lực sản xuất/phân phối, tính pháp lý (tình trạng hoạt động MST, xuất hóa đơn VAT) và sự phù hợp về MOQ."
      ]
    },
    {
      "stepTitle": "Thẩm định thực tế, kiểm mẫu và ký hợp đồng (Onboarding)",
      "actions": [
        "Kiểm tra hàng mẫu (Sample Testing) về chất lượng, bao bì, tem nhãn; đi khảo sát thực tế kho/xưởng đối với NCC chiến lược.",
        "Đàm phán và ký Hợp đồng nguyên tắc quy định rõ: Bảng giá, Thời hạn công nợ, Lead Time cam kết, Điều khoản phạt giao trễ và Quy định đổi trả hàng lỗi."
      ]
    },
    {
      "stepTitle": "Thiết lập Bảng chấm điểm Nhà cung cấp (Vendor Scorecard)",
      "actions": [
        "Xây dựng bộ trọng số đánh giá gồm 4 trụ cột (tổng 100%): Chất lượng hàng hóa (30%), Giao hàng đúng hạn & đủ lượng OTIF (30%), Giá cả & Công nợ (25%), Hỗ trợ & Phản hồi (15%).",
        "Thu thập dữ liệu khách quan từ phần mềm kho (phiếu nhập, phiếu trả hàng lỗi) và kế toán (hóa đơn, công nợ) hàng quý."
      ]
    },
    {
      "stepTitle": "Chấm điểm và phân hạng nhà cung cấp định kỳ",
      "actions": [
        "Tính điểm tổng hợp cho từng NCC theo thang 100 và xếp hạng: Hạng A (>= 85đ: Ưu tiên tăng tỷ trọng), Hạng B (70-84đ: Duy trì), Hạng C (50-69đ: Cảnh báo/Cải thiện), Hạng D (< 50đ: Ngừng hợp tác).",
        "Tổ chức họp đánh giá (Business Review) với các NCC trọng yếu để thông báo kết quả điểm số."
      ]
    },
    {
      "stepTitle": "Thực hiện kế hoạch cải thiện hoặc thay thế NCC",
      "actions": [
        "Yêu cầu NCC hạng C lập kế hoạch khắc phục (CAPA) trong 30-60 ngày đối với các lỗi giao trễ hoặc hàng hỏng.",
        "Kích hoạt NCC dự phòng (Backup Vendor) để chuyển dịch đơn hàng khỏi các NCC hạng D nhằm đảm bảo chuỗi cung ứng không bị đứt gãy."
      ]
    }
  ],
  "rules": [
    "Điểm Giao hàng đúng hạn & đủ lượng (OTIF) = (Số đơn PO giao đúng ngày cam kết và đủ số lượng / Tổng số đơn PO trong kỳ) * 100%.",
    "Tỷ lệ hàng lỗi (Defect Rate) = (Tổng số lượng sản phẩm lỗi khi kiểm tra nhập kho hoặc khách trả do lỗi SX / Tổng số lượng nhập trong kỳ) * 100%.",
    "Quy tắc phân bổ rủi ro nguồn cung: Với các mặt hàng chủ lực (Nhóm A), luôn duy trì ít nhất 2 nhà cung cấp (tỷ lệ tham khảo 70/30) để tránh phụ thuộc 100% vào một nguồn."
  ],
  "pitfalls": [
    "Chỉ chọn nhà cung cấp dựa trên giá chào thấp nhất mà bỏ qua Lead Time dài, tỷ lệ hàng lỗi cao hoặc không xuất được hóa đơn GTGT hợp lệ.",
    "Chấm điểm nhà cung cấp theo cảm tính của nhân viên mua hàng (thích hay ghét) thay vì dựa trên số liệu OTIF và tỷ lệ lỗi từ bộ phận kho.",
    "Không kiểm tra tình trạng pháp lý doanh nghiệp (bỏ trốn khỏi địa chỉ, bị khóa MST) trước khi chuyển tiền đặt cọc."
  ],
  "checklist": [
    "Bộ tiêu chí thẩm định và Checklist Onboarding nhà cung cấp mới (Pháp lý - Chất lượng - Năng lực).",
    "Mẫu Yêu cầu báo giá (RFQ) so sánh nhiều nhà cung cấp trên cùng một hệ quy chiếu.",
    "Bảng chấm điểm Nhà cung cấp (Vendor Scorecard) tự động tính điểm và phân hạng A/B/C/D.",
    "Mẫu Biên bản đánh giá định kỳ và Yêu cầu khắc phục (CAPA) gửi nhà cung cấp."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
