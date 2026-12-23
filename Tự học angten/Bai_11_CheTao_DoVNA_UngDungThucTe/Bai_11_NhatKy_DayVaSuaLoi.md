# NHẬT KÝ DẠY & SỬA LỖI — BÀI 11
## Chế tạo thật, Đo VNA Lab (SOLT), Sửa lệch Sim vs Meas bằng kit 0402 & Ứng dụng Đời sống thật

---

## 1. Kết quả kiểm tra Vòng 1
- **Điểm đạt được:** **`8.50 / 10.0`** — **Chưa Pass** (yêu cầu bổ sung 3 bí kíp thực chiến phòng Lab VNA cấp kỹ sư RF Viettel 20 triệu).
- **Điểm mạnh đã làm tốt:**
  - Nắm vững bản chất và tính đúng 100% bài toán hiệu chuẩn **SOLT** & **Port Extension** ($\Delta t$, góc xoay pha 1 chiều và 2 chiều).
  - Thực hiện chính xác thiết kế mạch phối hợp **L-match `0402`** và chọn chuẩn **`E24`**.
  - Nhận diện chính xác cả 4 sự cố đo VNA thực tế (dòng vỏ cáp, bàn sắt, dư thiếc SMA, vỏ nhựa ABS) và các quy tắc an toàn cơ bản.

---

## 2. Ba lỗ hổng thực chiến phát hiện ở Vòng 1

| STT | Mức trừ | Lỗ hổng kiến thức / kỹ năng | Hành động khắc phục của TA |
| :-: | :-: | :--- | :--- |
| **1** | `-0.50đ` | Chưa biết đo **Gain tuyệt đối** bằng phương pháp **2 ăng-ten giống hệt nhau trên VNA 2 cổng (`S21`)**, chưa biết dùng **`Time-Domain Gating`** để lọc tia phản xạ tường/bàn, và chưa nắm luật đổi **`IF Bandwidth (IFBW)`** ↔ sàn nhiễu (`-10 dB` mỗi bậc `10×`) & tốc độ quét. | Bổ sung **Mục 8.1** trong `Bai_11_GiaoTrinh.md` kèm ví dụ mẫu (`2.44 GHz`, `R = 3.0 m`, `S21 = -36.5 dB` → `G = +6.62 dBi`), vẽ trực quan **Panel (1) & Panel (3)** trong `fix11_DoGain_S21_BayDummyLoad_Q_va_IFBW_TimeGating.png`. |
| **2** | `-0.50đ` | Chưa cảnh giác bẫy **`"S11 đẹp = Tải giả đốt nhiệt"` (`Dummy Load Trap`)** do $Q_L$ hữu hạn của cuộn cảm `0402` ($R_{\text{loss}} = \omega L / Q_L$, làm giảm $\eta_{\text{match}}$ dù `S11 < -20 dB`) và chưa phân tích trade-off giữa nghiệm **`C–C`** vs **`C–L`**. | Bổ sung **Mục 8.2** kèm bảng tính kiểm chứng Python (`2.44 GHz`, `R_ant = 28 Ω`, `L = 3.9 nH`, `Q = 8 / 12 / 55 / 80`) và bảng so sánh **`C–C` vs `C–L`**, vẽ trực quan **Panel (2)** trong `fix11_...png`. |
| **3** | `-0.50đ` | Chưa biết kiểm chứng chéo **`Port Extension`** bằng cả **`Open` + `Short`**, còn lúng túng kỹ thuật **2 tay siết SMA `0.9 N·m`** (sợ hỏng Cal Kit), run tay khi hàn `0402`, và thiếu quy trình lật tẩy `$S_{11}$ đẹp giả` (`S21`/RSSI & *Wheeler Cap*). | Bổ sung **Mục 8.3** hướng dẫn cầm tay từng bước + vẽ trực quan **Panel (4)** trong `fix11_...png`. |

---

## 3. Hồ sơ tài liệu đã nâng cấp (Đợt sửa lỗi sau Vòng 1)
1. **Ảnh gỡ rối mới (170 DPI, đã kiểm tra thị giác bằng `read_file` sạch lỗi 100%):**
   - `images/fix11_DoGain_S21_BayDummyLoad_Q_va_IFBW_TimeGating.png`
2. **Giáo trình đã cập nhật:**
   - `Bai_11_GiaoTrinh.md` — bổ sung **Mục 8: 🩹 Góc Gỡ Rối & 3 Bí Kíp Phòng Lab VNA Đẳng Cấp Kỹ Sư Viettel** (nhúng `fix11_...png`).
3. **Đề kiểm tra Vòng 2 (tách bạch 100%, không đáp án):**
   - `Bai_11_DeKiemTra_Vong2.md` — 4 câu (`10.0 điểm`), số liệu mới hoàn toàn khác giáo trình, đã kiểm chứng đáp án chuẩn bằng Python.
4. **Trạng thái hiện tại:** **✅ ĐÃ PASS VÒNG 2 (`10.0 / 10.0` không tì vết!)** — hoàn tất đóng phiên Bài 11.

---

## 4. Kết quả kiểm tra Vòng 2 (`10.0 / 10.0` — PASS ✅)
- **Câu 1 (3.0 / 3.0):** Tính chuẩn xác đo Gain tuyệt đối bằng 2 ăng-ten giống hệt nhau (`5.80 GHz`, `R = 2.50 m`, `S21 = -40.2 dB` → $\lambda_0 = 5.17\text{ cm}$, `FSPL = 55.68 dB`, $G = +7.74\text{ dBi}$); tính đúng thời gian bay tia thẳng `LOS` (`8.34 ns`) vs tia phản xạ tường (`13.34 ns`) để đặt cửa sổ `Time-Domain Gating`.
- **Câu 2 (3.0 / 3.0):** Tính chuẩn xác bẫy `Dummy Load Trap` ($X_L = 72.35\ \Omega$; `Q = 10`: $R_{\text{loss}} = 7.24\ \Omega$, $\eta = 75.25\%$, đốt nhiệt `24.75%`, mất `1.24 dB`; `Q = 60`: $R_{\text{loss}} = 1.21\ \Omega$, $\eta = 94.80\%$, mất `0.23 dB`, chênh `1.01 dB`); giải thích sắc bén tại sao `S11` vẫn đẹp nhưng sóng yếu và trade-off chọn nhánh **`C–C`** (vỏ nhựa kín, siêu ít loss) vs **`C–L`** (ngoài trời/FPV/BTS Viettel, xả ESD tốt).
- **Câu 3 (2.0 / 2.0):** Tính chuẩn đổi **`IFBW`** (`100 kHz → 1 kHz` hạ sàn nhiễu `-20 dB` xuống `-82 dB`, thời gian quét tăng `100×` lên `2000 ms = 2.0 s`) + quy tắc dùng `10 kHz` lúc Live Tuning vs `1 kHz` lúc lưu `.s1p/.s2p`.
- **Câu 4 (2.0 / 2.0):** Nắm chắc kiểm chéo `Port Extension` bằng **`Short` ($\Gamma = -1$)**, kỹ thuật **2 tay siết cờ-lê lực SMA `0.9 N·m`** bảo vệ kim lõi Cal Kit, và 2 phương pháp lật tẩy `S11` giả (**`S21`/RSSI đối chứng** & **`Wheeler Cap`**).

---

## 5. Bốn bài học khắc cốt ghi tâm của Bài 11
1. **`SOLT` là trừ bì, `Port Extension` là dời vạch — luôn kiểm chéo cả `Open` (`+1`) lẫn `Short` (`-1`):** Bỏ quên hệ số `2` (đi – về) trong pha phản xạ `S11 = -2βℓ` hoặc bỏ quên dời mặt phẳng qua đường dẫn PCB sẽ khiến mạch phối hợp `L/C` bị tính sai hoàn toàn.
2. **`S11` đẹp chưa chắc đã bức xạ khỏe — coi chừng bẫy `Dummy Load Trap`!** Cuộn cảm `0402` rẻ tiền (`Q` thấp) biến năng lượng thành nhiệt qua $R_{\text{loss}} = \omega L / Q_L$ mà vẫn làm `S11` hiện đẹp; luôn chọn cuộn cảm **High-Q RF (`SRF > 3 f0`)**, tụ **`NP0/C0G`**, và đối chứng bằng **`S21`/RSSI hoặc `Wheeler Cap`**.
3. **Làm chủ 2 "vũ khí bí mật" của VNA 2 cổng:** Đo Gain tuyệt đối bằng **2 ăng-ten giống hệt nhau (`G = ½[S21 + FSPL]`)** kết hợp **`Time-Domain Gating`** cắt tia dội tường; điều chỉnh **`IFBW`** linh hoạt (`10 kHz` khi tinh chỉnh mượt, `1 kHz` khi xuất báo cáo — giảm `10×` thì nền nhiễu tụt `-10 dB`).
4. **Kỷ luật an toàn thiết bị tỷ đồng:** Đeo vòng **ESD**, siết SMA **2 tay bằng cờ-lê lực `0.9 N·m`** (không xoay thân cáp/kim lõi!), tuyệt đối không vượt `+20/+27 dBm` cổng VNA và **tuyệt đối CẤM cấp nguồn VTX FPV `5.8 GHz` khi chưa gắn ăng-ten**.
