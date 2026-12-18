import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
