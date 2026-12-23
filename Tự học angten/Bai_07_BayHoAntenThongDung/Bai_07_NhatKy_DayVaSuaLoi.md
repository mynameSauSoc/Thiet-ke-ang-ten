# 📓 NHẬT KÝ DẠY & SỬA LỖI — BÀI 07
### *(Giải phẫu 7 Họ Anten Thông dụng & Tự thiết kế bằng Công thức)*

---

## 1. Kết quả Vòng 1
- **Điểm số Vòng 1:** **`8.50 / 10.0`** — **Chưa đạt ngưỡng PASS** *(chuẩn kỹ sư thiết kế anten thật Viettel).*
- **Điểm mạnh ghi nhận:** Học sinh tính toán rất chính xác cả 5 câu lý thuyết, đặc biệt giải sạch bài thiết kế Microstrip Patch RO4003 5.5 GHz (Slide Ch.5 tr.37–38) và soi trúng 2 lỗi toán trong `Báo cáo Horn Antenna_Mẫu.pdf` trang 16.

---

## 2. Ba lỗ hổng thiết kế thực tế phát hiện ở Vòng 1

| # | Lỗ hổng | Điểm trừ | Bản chất cần vá ngay |
|---:|---|---:|---|
| **1** | Bẫy va chạm hình học **Inset-feed trên đế dày RO4003 ($h = 3.048\text{ mm}$)** | `-0.50đ` | Ở $5.5\text{ GHz}$ ($h/\lambda_0 = 5.6\%$), đường vi dải $50\ \Omega$ rộng tới $W_{50} \approx 7.12\ \text{mm}$ (chiếm gần 40% bề rộng Patch $W = 18.43\ \text{mm}$). Xẻ rãnh Inset-feed sẽ ăn lẹm gần nửa patch, phá nát mode $TM_{010}$ & phát xạ ký sinh mạnh → phải biết **4 kiểu feed Patch** (Inset-feed đế mỏng, Coaxial Probe, **Aperture-Coupled 2 lớp 5G**, Proximity-Coupled). |
| **2** | **Phối hợp Helical $140\ \Omega \to 50\ \Omega$** & **Chiều xoắn tạo RHCP/LHCP** | `-0.50đ` | Cắm thẳng cáp $50\ \Omega$ vào Helical $140\ \Omega$ bị $|S_{11}| = -6.49\ \text{dB}$ (dội `22.4%` công suất — TRƯỢT!). Cần đoạn biến áp $\lambda/4$ ($Z_q = \sqrt{50\times 140} \approx 83.67\ \Omega$) ở vòng đầu sát mass. Chiều xoắn đinh ốc tay phải → **RHCP**; xoắn ngược tay trái → **LHCP**. |
| **3** | **Tần số cắt đơn mode $TE_{10}$** của ống dẫn sóng cổ Loa Horn | `-0.50đ` | Ống chữ nhật $a \times b$ ($a > b$) có $f_{c,10} = c/(2a)$, $f_{c,20} = c/a$, $f_{c,01} = c/(2b)$. Dải đơn mode an toàn là $1.25 f_{c,10} \le f \le 0.95\min(f_{c,20}, f_{c,01})$ — dưới $f_{c,10}$ sóng tắt ngúm, trên $f_{c,20}$ mọc mode bậc cao làm méo đồ thị bức xạ. |

---

## 3. Bản nâng cấp giáo trình & học liệu đã thực hiện (chuẩn bị Vòng 2)
1. **Vẽ mới & kiểm tra thị giác hình gỡ rối** `images\fix07_4_kieu_feed_patch_helical_va_cutoff_horn.png` (DPI 170, `DejaVu Sans`, kiểm tra qua `read_file` sạch 100% không đè chữ):
   - Panel (1): 4 kiểu cấp nguồn Patch + hộp cảnh báo đỏ va chạm hình học RO4003 (`W50 ≈ 7.12 mm` vs `W = 18.43 mm`).
   - Panel (2): Phối hợp Helical $140\ \Omega \to 50\ \Omega$ bằng đoạn $\lambda/4$ ($Z_q = 83.7\ \Omega$, ví dụ $2.4\text{ GHz}$: $l_q = 31.25\text{ mm}$) + quy tắc chiều xoắn đinh ốc tay phải/trái.
   - Panel (3): Cửa sổ đơn mode $TE_{10}$ của ống dẫn sóng WR-90 băng X (`a = 22.86 mm, b = 10.16 mm` → `8.20–12.47 GHz`, khớp chuẩn công nghiệp `8.2–12.4 GHz`).
2. **Cập nhật `Bai_07_GiaoTrinh.md`**: bổ sung mục **`## 9. 🩹 Góc Gỡ Rối & 3 Kinh Nghiệm Thiết Kế Anten Thực Chiến (4 kiểu Feed Patch, Phối hợp Helical & Cutoff Cổ Loa)`** kèm ví dụ mẫu kiểm chứng Python (tách biệt số liệu với đề Vòng 2) và 3 bài tập mồi dễ → khó.
3. **Tạo đề kiểm tra Vòng 2**: `Bai_07_DeKiemTra_Vong2.md` (thang `10.0` điểm, 4 câu mới hoàn toàn, **KHÔNG đáp án / KHÔNG gợi ý lộ kết quả**):
   - Câu 1 (2.5đ): Va chạm Inset-feed RO4003 & chọn 2 phương pháp feed thay thế (đặc biệt mảng 5G băng rộng).
   - Câu 2 (2.5đ): Phối hợp Helical $1.5\text{ GHz}$ ($|\Gamma|, |S_{11}|$, biến áp $\lambda/4$: $Z_q, l_q$) & chiều xoắn LHCP.
   - Câu 3 (2.5đ): Kiểm tra tần số cắt WR-62 ($15.80 \times 7.90\text{ mm}$), vùng đơn mode `12–18 GHz` & cấp nhầm `8 GHz`.
   - Câu 4 (2.5đ): Nâng cấp Liang 2015 sang Rogers RO4003C (hiệu suất, kích thước $\lambda_g$, giới hạn Gain bức xạ 2 chiều & hướng nâng Gain lên `4–5 dBic`).

---

## 4. Kết quả Vòng 2 — **PASS 10.0 / 10.0 KHÔNG TÌ VẾT ✅**
- **Điểm số Vòng 2:** **`10.0 / 10.0`** — **CHÍNH THỨC PASS BÀI 07!**
- **Chi tiết chấm điểm:**
  - **Câu 1 (2.5 / 2.5):** Chỉ rõ bẫy `W50 ≈ 7 mm` chiếm gần 40% bề rộng Patch `W = 18.43 mm` trên RO4003 dày `3.048 mm`, phá nát cộng hưởng `TM₀₁₀` & bức xạ ký sinh; đề xuất đúng **Coaxial Probe** & **Aperture-Coupled** (chọn **Aperture-Coupled 15–25% BW** cho mảng 5G băng rộng).
  - **Câu 2 (2.5 / 2.5):** Cắm thẳng Helical `140 Ω → 50 Ω` cho `|Γ| = 0.4737, |S₁₁| = −6.49 dB` (trượt ngưỡng `−10 dB`); thiết kế đúng biến áp `λ/4` với `Zq = 83.67 Ω`, `lq = 50.00 mm @ 1.5 GHz` (không khí); xác định đúng **LHCP** quấn theo chiều đinh ốc tay trái.
  - **Câu 3 (2.5 / 2.5):** WR-62 (`15.80 × 7.90 mm`): tính chuẩn `fc,10 = 9.494 GHz`, `fc,20 = fc,01 = 18.987 GHz`, vùng đơn mode an toàn **`11.87–18.04 GHz`** bọc gọn dải `12–18 GHz`; giải thích đúng tín hiệu `8 GHz` bị suy giảm hàm mũ (*evanescent cutoff*, không truyền qua cổ loa).
  - **Câu 4 (2.5 / 2.5):** Đổi FR-4 → Rogers RO4003C giúp tăng mạnh `η_rad` và Gain; giảm `ε_r` làm `λ_g = λ₀/√ε_reff` dài ra nên kích thước vật lý anten phải **làm hơi to lên** để giữ nguyên `f_r`; giải thích đúng trần Gain bức xạ 2 chiều (`~1–2 dBic`) và đề xuất đặt mặt phản xạ / AMC phía sau để gom 1 phía (`~4–5 dBic`).

---

## 5. Bốn bài học khắc cốt (bỏ túi đi phỏng vấn Viettel 20 triệu)
1. **Đừng tin mù quáng Inset-feed trên đế dày:** Trước khi xẻ rãnh Patch, luôn tính trước bề rộng đường `50 Ω` (`W50`) so với bề rộng `W`! Đế dày (`h > 0.02λ₀`) → chuyển ngay sang **Coaxial Probe** hoặc **Aperture-Coupled 2 lớp** (15–25% BW cho 5G).
2. **Helical Axial-mode luôn cần Matching + Đúng chiều xoắn:** `140 Ω → 50 Ω` cắm thẳng trượt ngay (`−6.49 dB`); dùng đoạn biến áp `λ/4` (`Zq = 83.7 Ω`) ở vòng đầu sát mass. Xoắn **tay phải → RHCP**, **tay trái → LHCP**.
3. **Luôn kiểm tra cửa sổ đơn mode cổ Loa Horn trước khi gia công:** `1.25·fc,10 ≤ f ≤ 0.95·min(fc,20, fc,01)` — dưới `fc,10` sóng tắt ngúm (*evanescent*), trên `fc,20` mọc mode bậc cao méo đồ thị bức xạ. *(Và luôn kiểm chéo bảng tính như 2 lỗi trang 16 báo cáo Horn mẫu!)*
4. **Mẹo cao thủ khi đặt mặt phản xạ sau anten CP kiểu Liang 2015 *(kết nối Bài 03 & Bài 05)*:** Phản xạ sóng **phân cực tròn (CP)** trên mặt kim loại **PEC** bị **đảo chiều tay** (`RHCP → LHCP`!) — do đó nếu đặt tấm PEC cách `λ/4` phía sau anten CP thì phải tính kỹ pha chồng chất kẻo làm hỏng tỷ số trục `AR`, hoặc **ưu tiên bề mặt AMC/EBG (pha phản xạ `0°`)** để vừa giữ nguyên chiều quay CP vừa giữ anten siêu mỏng!

