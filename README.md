# Tìm kiếm, đánh giá và chấm điểm nhà cung cấp hàng hóa định kỳ

> **Nhóm chuyên môn:** Bán lẻ, POS, Kho vận & Chuỗi cung ứng | **Kho độc lập:** `vbc-official/rtl-vendor-sourcing-scorecard` | **Giấy phép:** MIT

Xây dựng quy trình tìm kiếm (Sourcing), thẩm định năng lực (Onboarding) và bảng chấm điểm nhà cung cấp (Vendor Scorecard) định kỳ theo các tiêu chí Giá, Chất lượng, Giao hàng đúng hạn và Dịch vụ hỗ trợ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Tìm kiếm, đánh giá và chấm điểm nhà cung cấp hàng hóa định kỳ** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Cần tìm nhà cung cấp mới để đa dạng hóa nguồn hàng hoặc giảm sự phụ thuộc vào một nhà cung cấp độc quyền.
- Nhà cung cấp hiện tại thường xuyên giao hàng trễ, giao thiếu, chất lượng không đồng đều hoặc tăng giá bất thường.
- Cần cơ sở dữ liệu minh bạch để đàm phán lại công nợ, chiết khấu hoặc loại bỏ các nhà cung cấp yếu kém vào cuối quý/năm.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `rtl-vendor-sourcing-scorecard` để thực hiện: Tìm kiếm, đánh giá và chấm điểm nhà cung cấp hàng hóa định kỳ."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Tìm kiếm, đánh giá và chấm điểm nhà cung cấp hàng hóa định kỳ."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Tìm kiếm, đánh giá và chấm điểm nhà cung cấp hàng hóa định kỳ."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Thương mại 2005 và Bộ luật Dân sự 2015 về hợp đồng mua bán hàng hóa, bảo hành và phạt vi phạm giao hàng.
- Tiêu chuẩn Quản lý chất lượng ISO 9001 (Điều khoản 8.4 về Kiểm soát quá trình, sản phẩm và dịch vụ do bên ngoài cung cấp).
- Quy định về hóa đơn chứng từ hợp pháp, chứng nhận xuất xứ (CO), chất lượng (CQ) hoặc công bố sản phẩm lưu hành tại Việt Nam.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Nhu cầu nguồn hàng** | Nhóm sản phẩm cần tìm, tiêu chuẩn kỹ thuật/chất lượng, sản lượng dự kiến và mức giá mục tiêu. |
| **Hồ sơ pháp lý NCC** | Giấy chứng nhận ĐKDN, thông tin tài khoản ngân hàng, hồ sơ công bố chất lượng/VSATTP/CO-CQ (nếu ngành đặc thù). |
| **Dữ liệu lịch sử giao nhận** | Tổng số đơn PO đã đặt, số đơn giao đúng hạn/đủ lượng, tỷ lệ hàng lỗi trả về (Defect Rate) trong kỳ. |
| **Điều khoản thương mại** | Giá vốn, công nợ (Net 15/30/45), MOQ, chính sách đổi trả hàng cận date/lỗi và hỗ trợ marketing. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Nhu cầu nguồn hàng": "<Nhóm sản phẩm cần tìm, tiêu chuẩn kỹ thuật/chất >",
  "Hồ sơ pháp lý NCC": "<Giấy chứng nhận ĐKDN, thông tin tài khoản ngân h>",
  "Dữ liệu lịch sử giao nhận": "<Tổng số đơn PO đã đặt, số đơn giao đúng hạn/đủ l>",
  "Điều khoản thương mại": "<Giá vốn, công nợ (Net 15/30/45), MOQ, chính sách>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Tìm kiếm và sàng lọc sơ bộ (Sourcing & RFI)
  - Tìm kiếm danh sách nhà cung cấp tiềm năng từ hội chợ, sàn B2B, danh bạ ngành hoặc giới thiệu; gửi Yêu cầu thông tin (RFI) và Yêu cầu báo giá (RFQ) tối thiểu 3 NCC.
  - Sàng lọc sơ bộ năng lực sản xuất/phân phối, tính pháp lý (tình trạng hoạt động MST, xuất hóa đơn VAT) và sự phù hợp về MOQ.

### Bước 2: Thẩm định thực tế, kiểm mẫu và ký hợp đồng (Onboarding)
  - Kiểm tra hàng mẫu (Sample Testing) về chất lượng, bao bì, tem nhãn; đi khảo sát thực tế kho/xưởng đối với NCC chiến lược.
  - Đàm phán và ký Hợp đồng nguyên tắc quy định rõ: Bảng giá, Thời hạn công nợ, Lead Time cam kết, Điều khoản phạt giao trễ và Quy định đổi trả hàng lỗi.

### Bước 3: Thiết lập Bảng chấm điểm Nhà cung cấp (Vendor Scorecard)
  - Xây dựng bộ trọng số đánh giá gồm 4 trụ cột (tổng 100%): Chất lượng hàng hóa (30%), Giao hàng đúng hạn & đủ lượng OTIF (30%), Giá cả & Công nợ (25%), Hỗ trợ & Phản hồi (15%).
  - Thu thập dữ liệu khách quan từ phần mềm kho (phiếu nhập, phiếu trả hàng lỗi) và kế toán (hóa đơn, công nợ) hàng quý.

### Bước 4: Chấm điểm và phân hạng nhà cung cấp định kỳ
  - Tính điểm tổng hợp cho từng NCC theo thang 100 và xếp hạng: Hạng A (>= 85đ: Ưu tiên tăng tỷ trọng), Hạng B (70-84đ: Duy trì), Hạng C (50-69đ: Cảnh báo/Cải thiện), Hạng D (< 50đ: Ngừng hợp tác).
  - Tổ chức họp đánh giá (Business Review) với các NCC trọng yếu để thông báo kết quả điểm số.

### Bước 5: Thực hiện kế hoạch cải thiện hoặc thay thế NCC
  - Yêu cầu NCC hạng C lập kế hoạch khắc phục (CAPA) trong 30-60 ngày đối với các lỗi giao trễ hoặc hàng hỏng.
  - Kích hoạt NCC dự phòng (Backup Vendor) để chuyển dịch đơn hàng khỏi các NCC hạng D nhằm đảm bảo chuỗi cung ứng không bị đứt gãy.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Điểm Giao hàng đúng hạn & đủ lượng (OTIF) = (Số đơn PO giao đúng ngày cam kết và đủ số lượng / Tổng số đơn PO trong kỳ) * 100%.
- Tỷ lệ hàng lỗi (Defect Rate) = (Tổng số lượng sản phẩm lỗi khi kiểm tra nhập kho hoặc khách trả do lỗi SX / Tổng số lượng nhập trong kỳ) * 100%.
- Quy tắc phân bổ rủi ro nguồn cung: Với các mặt hàng chủ lực (Nhóm A), luôn duy trì ít nhất 2 nhà cung cấp (tỷ lệ tham khảo 70/30) để tránh phụ thuộc 100% vào một nguồn.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chỉ chọn nhà cung cấp dựa trên giá chào thấp nhất mà bỏ qua Lead Time dài, tỷ lệ hàng lỗi cao hoặc không xuất được hóa đơn GTGT hợp lệ.
- [!] Chấm điểm nhà cung cấp theo cảm tính của nhân viên mua hàng (thích hay ghét) thay vì dựa trên số liệu OTIF và tỷ lệ lỗi từ bộ phận kho.
- [!] Không kiểm tra tình trạng pháp lý doanh nghiệp (bỏ trốn khỏi địa chỉ, bị khóa MST) trước khi chuyển tiền đặt cọc.

### Checklist đầu ra bắt buộc
- [ ] Bộ tiêu chí thẩm định và Checklist Onboarding nhà cung cấp mới (Pháp lý - Chất lượng - Năng lực).
- [ ] Mẫu Yêu cầu báo giá (RFQ) so sánh nhiều nhà cung cấp trên cùng một hệ quy chiếu.
- [ ] Bảng chấm điểm Nhà cung cấp (Vendor Scorecard) tự động tính điểm và phân hạng A/B/C/D.
- [ ] Mẫu Biên bản đánh giá định kỳ và Yêu cầu khắc phục (CAPA) gửi nhà cung cấp.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/rtl-vendor-sourcing-scorecard.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\rtl-vendor-sourcing-scorecard` (Windows) hoặc `~/.gemini/config/plugins/rtl-vendor-sourcing-scorecard` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/rtl-vendor-sourcing-scorecard/` vào `.agents/skills/rtl-vendor-sourcing-scorecard` hoặc `.claude/skills/rtl-vendor-sourcing-scorecard`.

### Cấu trúc tệp trong Repository
```text
rtl-vendor-sourcing-scorecard/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/rtl-vendor-sourcing-scorecard/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
