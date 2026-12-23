# NHẬT KÝ DẠY & SỬA LỖI — BÀI 04: ĐỒ THỊ SMITH & PHỐI HỢP TRỞ KHÁNG THỰC CHIẾN

## 1. Kết quả Đánh giá Vòng 1
- **Điểm Vòng 1:** **8.50 / 10.0** (**CHƯA PASS** chuẩn 10/10 Kỹ sư RF Viettel 20 triệu).
- **Điểm mạnh:** Học sinh đã nắm vững giải phẫu bản đồ Smith Chart, quy tắc La bàn 4 hướng (nối tiếp vòng $r$ đỏ, song song vòng $g$ xanh, quay đường truyền CW về phía nguồn), biến áp $\lambda_g/4$ và vai trò mạng $\Pi$ 3 pad 0402 trên PCB RF.
- **Lưu ý tổ chức thư mục:** Toàn bộ hình ảnh `fig01..04` đã được Giáo viên quy hoạch vào `./images/`, và ảnh gỡ rối mới `fix04` được lưu thẳng tại `./images/fix04_tai_phuc_absorption_va_single_stub.png`.

---

## 2. Ba lỗ hổng thực chiến phát hiện ở Vòng 1

| STT | Lỗ hổng | Điểm trừ | Bản chất vấn đề |
| :---: | :--- | :---: | :--- |
| **1** | **Trùng số Ví dụ 1 (`50+j50 Ω`) & chưa biết Kỹ thuật Hấp thụ (Absorption) cho tải phức** | −0.50đ | Bài cũ chỉ giải tải thuần trở (`25 Ω`). Trên VNA thực tế anten luôn là tải phức (ví dụ `15 + j25 Ω`, `20 + j10 Ω`). Người mới hay mắc thừa **3 linh kiện** (khử hết phần ảo → thêm phần ảo mới → song song) thay vì **gộp/hấp thụ** phần ảo có sẵn vào nhánh chữ L để chỉ tốn đúng **2 linh kiện**. |
| **2** | **Thiếu Phối hợp Dây chêm mạch in (Single Shunt Stub) cho dải cao tần (> 5 GHz)** | −0.50đ | Ở băng X / Radar / 5G (`5.8–28 GHz`), linh kiện dán 0402 dính bẫy **SRF (tự cộng hưởng ký sinh)** và tụt hệ số $Q$ nghiêm trọng. Phải dùng dây chêm microstrip chữ T (2 bước trên Smith Chart: đoạn `d` chạm `g = 1` → stub hở/ngắn kéo về tâm). |
| **3** | **Chưa phân biệt 2 nghiệm Low-pass vs High-pass & Bẫy $Q \leftrightarrow$ Băng thông** | −0.50đ | Chưa phân định rõ khi nào ưu tiên **Low-pass** ($L$ nối tiếp + $C$ song song: lọc hài bậc 2/3 của PA) vs **High-pass** ($C$ nối tiếp + $L$ song song: chặn DC + xả tĩnh điện ESD xuống GND), và quy luật băng thông $FBW \propto 1/Q$. |

---

## 3. Các nâng cấp Trợ lý Giáo viên đã thực hiện cho Vòng 2

1. **Vẽ mới & kiểm chứng thị giác 100% ảnh gỡ rối:**
   - `./images/fix04_tai_phuc_absorption_va_single_stub.png` (DPI 170, `DejaVu Sans`, tính trực tiếp qua `Γ = (z−1)/(z+1)` và `y = 1/z`).
   - **Nửa trái:** Lộ trình Smith Chart + sơ đồ mạch minh họa **Absorption** cho `Z_A = 15 + j25 Ω @ 2.4 GHz` (gộp `+j22.91 Ω`, chỉ dùng tụ nối tiếp nhỏ `−j2.09 Ω` (`C_s = 31.8 pF`) + tụ song song `C_p = 2.03 pF`, kiểm chứng `Z_in = 50.00 + j0.00 Ω`, kèm cảnh báo kiểm tra SRF).
   - **Nửa phải:** Bản vẽ microstrip chữ T + quỹ đạo Smith Chart 2 bước của **Single Shunt Open-Stub** cho `Z_L = 60 − j80 Ω @ 5.8 GHz, ε_reff = 3.0` (`d = 0.1104 λ_g = 3.30 mm`, `l_s = 0.3450 λ_g = 10.30 mm`, kiểm chứng `Z_in = 50.00 + j0.00 Ω`) + bảng so sánh **Low-pass vs High-pass** và **bẫy $Q$ / SRF 0402**.
   - Đã kiểm tra thị giác bằng `read_file` qua 2 vòng, sạch 100% không đè chữ, không tràn khung.

2. **Bổ sung trực tiếp vào `Bai_04_GiaoTrinh.md`:**
   - Thêm mục **`## 8. 🩹 Góc Gỡ Rối & Nâng Tầm Thực Chiến RF`** gồm:
     - Mục 8.1: Quy trình 4 bước Hấp thụ (Absorption) + Ví dụ mẫu 8.1 (`15 + j25 Ω @ 2.4 GHz`).
     - Mục 8.2: Lý thuyết SRF & công thức Single Shunt Open/Short Stub + Ví dụ mẫu 8.2 (`60 − j80 Ω @ 5.8 GHz, ε_reff = 3.0`).
     - Mục 8.3: Bảng chọn Low-pass vs High-pass & quy luật $FBW \propto 1/Q$.
   - *Mọi số liệu ví dụ mới đều tách biệt hoàn toàn với đề Vòng 2.*

3. **Tạo đề kiểm tra mới `Bai_04_DeKiemTra_Vong2.md`:**
   - Thang **10.0 điểm**, 4 câu hoàn toàn mới (3.0đ / 2.5đ / 2.5đ / 2.0đ), **KHÔNG chứa đáp án hay gợi ý lộ kết quả**.
   - Câu 1: Absorption tải phức `20 + j10 Ω @ 2.45 GHz` (Low-pass 2 LK + kiểm chứng ngược).
   - Câu 2: Đảo cực `R_A = 100 Ω @ 1.0 GHz` (High-pass `L` song song + `C` nối tiếp chặn DC/xả ESD + kiểm chứng ngược).
   - Câu 3: Single Shunt Open-Stub băng X (`10 GHz, y_1 = 1 + j1.0, ε_reff = 2.25`).
   - Câu 4: Phỏng vấn Viettel (SRF tụ/suy giảm $Q$ cuộn cảm 0402 ở 10 GHz & so sánh băng thông Anten A `25 Ω` vs Anten B `5 Ω`).

---

## 4. Kết quả Kiểm tra Vòng 2 (**10.0 / 10.0 — PASS không tì vết!**)

| Câu | Nội dung kiểm tra | Điểm | Kết quả học sinh đạt được |
| :---: | :--- | :---: | :--- |
| **1** | Tải phức Absorption `20 + j10 Ω @ 2.45 GHz` | **3.0 / 3.0** | `Q = 1.2247`, `X_{s,tổng} = 24.49 Ω` → hấp thụ `+j10 Ω`, thêm `L = 0.94 nH` + `C = 1.59 pF`; kiểm chứng ngược đại số phức đúng `50.00 + j0.00 Ω`. |
| **2** | Mạng High-pass `100 Ω → 50 Ω @ 1.0 GHz` | **2.5 / 2.5** | Bố trí đúng nhánh song song phía `100 Ω` (`R_lớn`), `Q = 1.0`, `L = 15.92 nH`, `C = 3.18 pF`; kiểm chứng ngược đúng `50 + j0 Ω`. |
| **3** | Single Shunt Open-Stub băng X `10 GHz, ε_reff = 2.25` | **2.5 / 2.5** | `λ_g = 20.0 mm`, cần `jb_stub = −j1.0` → tự tìm đúng `β l_s = 3π/4 rad` → `l_s = 7.50 mm` (không cần gợi ý lộ đáp số!). |
| **4** | Phỏng vấn Viettel: SRF, tổn hao `Q` & `FBW ∝ 1/Q` | **2.0 / 2.0** | Giải thích sắc bén `L_ESL` biến tụ thành cuộn cảm quá SRF, tụt `Q` cuộn cảm 0402 ở `10 GHz`, và lý giải Anten A (`25 Ω`, `Q = 1.0`) bền băng thông hơn Anten B (`5 Ω`, `Q = 3.0`) khi lắp vỏ nhựa/cầm tay. |

---

## 5. Bốn bài học "khắc cốt ghi tâm" từ Bài 04
1. **La bàn 4 hướng Smith Chart bất bại:** Nối tiếp đi trên vòng **đỏ $r$** (`L` CW về Hở mạch, `C` CCW); Song song đi trên vòng **xanh $g$** (`C` CW về Ngắn mạch, `L` CCW); đường truyền về phía nguồn xoay **CW** (`1 vòng = 0.5 λ_g`).
2. **Kỹ thuật Hấp thụ (Absorption) tiết kiệm 1 linh kiện:** Với tải phức trên VNA, **đừng** xóa sạch phần ảo rồi xây lại — hãy gộp phần ảo có sẵn vào nhánh chữ L (`X_thêm = X_{s,tổng} − X_A`) để giữ đúng **2 linh kiện** tối ưu tổn hao & BOM!
3. **Chọn đúng Low-pass vs High-pass & mạng `Π` 3 pad 0402:** Low-pass (`L` nối tiếp + `C` song song) lọc hài bậc 2/3 của PA; High-pass (`C` nối tiếp + `L` song song) chặn DC & xả tĩnh điện ESD xuống GND; trên PCB RF luôn chừa sẵn 3 pad 0402 chữ `Π` để linh hoạt tune VNA.
4. **Dải cao tần (> 5 GHz) & giới hạn `Q`:** Linh kiện 0402 gặp bẫy **SRF** và tổn hao `Q` → chuyển sang **Single Shunt Stub** microstrip; luôn thiết kế anten càng gần `50 Ω` càng tốt vì **`FBW ∝ 1/Q`**.

**Trạng thái:** ✅ **ĐÃ ĐÓNG PHIÊN BÀI 04 (10.0 / 10.0)** — Sẵn sàng mở Bài 05!
