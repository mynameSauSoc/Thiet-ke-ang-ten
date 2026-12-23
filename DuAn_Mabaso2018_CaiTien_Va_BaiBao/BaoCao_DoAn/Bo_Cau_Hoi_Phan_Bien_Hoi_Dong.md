# BỘ 20 CÂU HỎI PHẢN BIỆN HỘI ĐỒNG & TRẢ LỜI CHUẨN KỸ SƯ (MABASO & KUMAR, 2018)

Tài liệu chuẩn bị cho buổi bảo vệ đồ án / thẩm định kỹ thuật bởi Hội đồng 3 thầy cô chuyên ngành Anten & Siêu cao tần. Mọi số liệu đều trích xuất trực tiếp từ CSV thật của **ANSYS HFSS 2020 R1** và bài báo gốc *IJMOT*, Vol. 13, No. 5, Sept. 2018.

---

### Câu 1. Patch vuông `25 × 25 mm` trên FR-4 (`εr = 4.4, h = 1.5 mm`) có tần số cộng hưởng lý thuyết là bao nhiêu? Vì sao bài báo lại đạt `2.365 GHz`?
**Trả lời:** Theo mô hình đường truyền (TLM), patch `25 × 25 mm` không DGS có $\varepsilon_{\text{reff}} = 3.996$, $\Delta L = 0.688\text{ mm}$, $L_{\text{eff}} = 26.377\text{ mm}$ → $f_{\text{TM01}} = 2.845\text{ GHz}$. Do đầu dò SMA đặt lệch theo trục `+Y` (`xf = -1.0 mm, yf = +6.5 mm`, gần trục đối xứng `X`), patch kích thích mode **`TM₀₁` phân cực tuyến tính dọc trục `Y` (`E ∥ Y`)**. Muốn cộng hưởng ở `2.40 GHz` không dùng DGS phải dùng patch `38.04 × 29.48 mm`. Nhờ 3 khe DGS (A, B, C) cắt dòng hồi tiếp ground, tạo sóng chậm `L_dgs–C_dgs`, `f₁` bị kéo xuống `2.365 GHz` (CST) và `2.370 GHz` (HFSS `gốc V11`) — giảm **16.7% tần số** (patch chỉ còn `0.197λ₀ × 0.197λ₀`).

### Câu 2. Bài báo không cho tọa độ tâm `(x, y)` của Slot A, B, C và không nêu `c, d` là bán trục hay trục toàn phần. Bạn đã xác định chúng như thế nào?
**Trả lời:** Đo tỷ lệ pixel chéo trên bản vẽ CAD `Fig. 1(b)` và ảnh mạch thật `Fig. 3(a)–(b)`. Trên `Fig. 1(b)`, hai mũi tên `c, d` đi **từ tâm elip ra biên** → chứng minh `c = 5 mm, d = 3 mm` là **bán trục** (toàn phần `10 × 6 mm`, khớp `~9.14 × 5.60 mm` trên ảnh thật sau ăn mòn `~0.4 mm`). Kết hợp dò tham số 14 cấu hình (`V1–V14`) giữ **100% thông số Table 1**, nghiệm **`V11`** (`Slot A: (-18.5, 9.0)`, `Slot B: (-10.0, -7.6)`, `Slot C: (13.5, 0.0), rot=0°`) tái lập chính xác cả băng 1 lẫn đỉnh đo VNA băng 2.

### Câu 3. Vì sao ở bản Bản tái dựng `V11`, đỉnh `f₂` rơi vào `5.510 GHz` thay vì `5.881 GHz` như đường CST mô phỏng? Đó là lỗi hay điểm cộng?
**Trả lời:** Đó là **phát hiện vật lý đắt giá và là điểm cộng lớn**! Số hóa trực tiếp đường nét đứt đỏ (**Measured VNA**) trên `Fig. 4` trang 5 của bài báo cho thấy mẫu mạch thật cộng hưởng ở **`~2.321 GHz (-19.5 dB)`** và **`~5.476 GHz (-17.2 dB)`** (CST `5.881 GHz` lệch tới **`+405 MHz`** so với mẫu thật của chính tác giả!). Mô hình FEM 3D đầy đủ đầu nối đồng trục RP-SMA trên HFSS `V11` dự báo **`f₁ = 2.370 GHz` (`0.22%` so với CST)**, **`BW₁ = 87.6` vs `82.9 MHz`**, **`BW₂ = 163.7` vs `162.1 MHz`** và **`f₂ = 5.510 GHz`** (chỉ lệch **`+34 MHz` / `0.62%`** so với VNA thực nghiệm!). *(Ngoài cửa sổ `2–6 GHz` của bài báo, mode thứ ba `6.260 GHz` vẫn được báo cáo trung thực 100%.)*

### Câu 4. Tại sao hiệu suất bức xạ `η_rad` trong HFSS (`67.36% / 55.33%` ở `gốc`, `69.36% / 64.79%` ở `cải tiến`) thấp hơn `82.5–88.9%` trong Table 3 bài báo?
**Trả lời:** Bài báo không công bố `tan δ` của FR-4. Trong HFSS, em dùng **FR-4 thương mại chuẩn `tan δ = 0.02`** và đồng **2D `Finite Conductivity (σ = 5.8×10⁷ S/m)`**. Khi đối chứng **`V14`** (`tan δ = 0.004`), dải thông hẹp lại rõ và mode `6.26 GHz` bị triệt sâu; còn khi chuyển hẳn sang **`Rogers RO4003C` (`tan δ = 0.0027`)**, `η_rad` tăng vọt lên **`92.43%` (`2.44 GHz`)** và **`95.69%` (`5.84 GHz`)**. Điều này chứng minh `tan δ = 0.02` của FR-4 thật là nguyên nhân trực tiếp tạo ra chênh lệch ~`23–30%` hiệu suất.

### Câu 5. Trình bày vai trò riêng của từng nhóm khe DGS qua quá trình *Design Evolution* (`Ant.1 → Ant.2 → Ant.3`) của bản cải tiến!
**Trả lời:** Trên cùng `Patch = 23.5 × 23.5 mm`, FR-4 `1.6 mm`:
- `Ant.1` (Patch trơn, không DGS): `f₁ = 2.930 GHz` (`-13.21 dB`, BT `0.0%`), `f₂ = 5.830 GHz` (WLAN `87.8%`).
- `Ant.2` (`+Slot A, B`, chưa có `C`): Hiệu ứng sóng chậm kéo `f₁` tụt **`-460 MHz`** về `2.470 GHz` (`-31.99 dB`, BT `73.0%`), `f₂ = 5.840 GHz` (`-42.67 dB`, WLAN `85.0%`).
- `Ant.3` (`+Slot C` xoay `90°` tại `(12.5, 0)`): Kéo nốt `f₁` về **`2.440 GHz`** và `f₂` về **`5.800 GHz`**, đạt **`100.0%` Bluetooth và `100.0%` WLAN 5.8 GHz**!

### Câu 6. Chứng minh bằng số liệu *Parametric Study* rằng có thể chỉnh độc lập băng thấp và băng cao!
**Trả lời:** Khi quét **`Y_slotB`** qua bộ giá trị `-5.4 → -5.8 → -5.9 → -6.4 mm` (tại `Lp = 23.5 mm, Yf = 6.2 mm`), `f₁` dịch tuyến tính từ `2.400 → 2.430 → 2.440 → 2.470 GHz` (**`Δf₁/ΔYB ≈ 70 MHz/mm`**), trong khi **`f₂` giữ bất biến tại `5.80–5.81 GHz`** (lệch `< 10 MHz` trên cả `1 mm`!). Kết hợp bước tinh chỉnh cuối **`YB = -5.97 mm, Yf = 6.5 mm`** (bản chốt cải tiến) vẫn giữ nguyên `f₁ = 2.440 GHz (-33.18 dB)` và `f₂ = 5.800 GHz (-20.49 dB)`. Ngược lại, quét `Lp = Wp` (`22.5 → 24.5 mm`) dịch `f₁` **`-115 MHz/mm`** và `f₂` **`-240 MHz/mm`**. Như vậy quy trình thiết kế rất trực quan: chọn `Lp` chốt `f₂`, sau đó dịch `Y_slotB` chốt `f₁`!

### Câu 7. Làm thế nào bạn cân đối biên an toàn ≥ +10.0 MHz cả hai đầu cho băng Bluetooth `2.400–2.4835 GHz` ở bản chốt cải tiến?
**Trả lời:** Khi đặt đầu dò tại `Yf = 6.2 mm`, phân tích `Zin_ReIm.csv` cho thấy ở rìa trên `2.49 GHz`, `Re(Zin)` suy giảm nhanh khiến biên trên Bluetooth hụt nhẹ dưới mốc `+10 MHz`. Do đó, bằng cách dịch nhẹ đầu dò lên **`Yf = 6.5 mm`** (trở lại đúng vị trí `Table 1` bài báo!) kết hợp **`YB = -5.97 mm`**, `Re(Zin)` tại `2.44 GHz` đạt **`49.41 + j2.10 Ω`**, giúp nới `BW₁` lên **`107.09 MHz`** (`2.3882–2.4953 GHz`) và **đạt biên dư cân đối tuyệt đối `+11.78 MHz` (biên dưới, `S11 = -12.03 dB`) và `+11.82 MHz` (biên trên, `S11 = -11.92 dB`)**, trong khi WLAN `5.8 GHz` vẫn phủ `100.0%` (`+14.65 / +22.13 MHz`).

### Câu 8. Hãy giải thích sự khác biệt giữa `Directivity`, `Gain`, và `Realized Gain` — và lỗi ở `Fig. 7` bài báo gốc!
**Trả lời:** `G = η_rad · D` (chỉ trừ tổn hao dẫn/điện môi); `G_real = (1 - |S11|²) · G = η_total · D` (trừ thêm phản xạ tại cổng; `η_total = RadiatedPower / P_inc (1 W)` trích trực tiếp từ `AntParams_Low.csv` và `AntParams_High.csv`). Tại `2.44 GHz` bản cải tiến: `D = 5.25 dBi`, `η_rad = 69.36%` → `G = 3.66 dBi`, `S11 = -33.18 dB` → `G_real = 3.65 dBi`, `η_total = 69.25%`. Tại biên `2.400 GHz` (`S11 = -12.03 dB`), `G_real` tụt còn `3.39 dBi` (`-0.26 dB`). Ngược lại, `Fig. 7` bài báo vẽ `Max. Gain` tăng trơn ngay cả tại `3.5–4.5 GHz` khi `|S11| ≈ -0.3 dB` (>93% công suất phản xạ!) và không hề báo cáo `Realized Gain`.

### Câu 9. Trở kháng vào phức `Z_in(f)` tại hai tần số cộng hưởng của bản cải tiến đạt bao nhiêu?
**Trả lời:** Trích xuất trực tiếp từ `Zin_ReIm.csv` của HFSS:
- Tại **`2.44 GHz`:** `Z_in = 49.41 + j2.10 Ω` (gần như thuần trở `50 Ω` lý tưởng, `|S11| = -33.18 dB`).
- Tại **`5.80 GHz`:** `Z_in = 60.25 + j1.88 Ω` (điện kháng gần `0 Ω`, `|S11| = -20.49 dB`).
Trên biểu đồ Smith, cả hai điểm đều nằm sát tâm `(1, 0)` bằng hai màu marker phân biệt rõ.

### Câu 10. Đặc tính phân cực trực giao (`E-plane / H-plane`) và phân cực chéo (`Co-pol vs Cross-pol`) của bản cải tiến như thế nào?
**Trả lời:** Từ tọa độ cầu và `Pattern_Low.csv` (`2.44 GHz`), `Pattern_High.csv` (`5.80 GHz`), do đầu dò SMA lệch trục `+Y` (`xf = -1.0, yf = +6.5 mm`):
- **Băng 1 (`2.44 GHz`, mode `TM₀₁`, `E ∥ Y`):**
  - **E-plane = `YZ` (`φ = 90°`)**: `Co-pol = RealG θ` (`3.67 dBi @ 4°`), `X-pol = RealG φ` (`-26.66 dBi`) → **`XPD = 30.33 dB`**, `HPBW = 85.5°` (thắt nút rõ ở `θ = ±90°`).
  - **H-plane = `XZ` (`φ = 0°`)**: `Co-pol = RealG φ` (`3.66 dBi @ 4°`), `X-pol = RealG θ` (`-25.50 dBi`) → **`XPD = 29.16 dB`**, `HPBW = 107.0°` (không thắt nút).
- **Băng 2 (`5.80 GHz`, mode bậc cao tải DGS xoay phân cực trực giao `90°` sang trục `X`, `E ∥ X`):**
  - **E-plane = `XZ` (`φ = 0°`)**: `Co-pol = RealG θ` (`5.84 dBi @ θ = -40°`), `X-pol = RealG φ` (`-30.34 dBi`) → **`XPD = 36.18 dB`**, `HPBW = 52.0°`.
  - **H-plane = `YZ` (`φ = 90°`)**: `Co-pol = RealG φ` (`-6.38 dBi @ 2°`), `X-pol = RealG θ` (`-15.49 dBi`) → `XPD = 9.11 dB` (do búp chính `5.80 GHz` nằm trên mặt `φ = 0°/190°`, không nằm ở lát cắt `φ = 90°`).

### Câu 11. Góc cực đại bức xạ 3D toàn cầu `Sphere_3D` tại `5.80 GHz` nằm ở đâu? Vì sao không ở `θ = 0°`?
**Trả lời:** Quét `Gain3D_High.csv` cho đỉnh **`6.02 dBi` tại `(θ = 40°, φ = 190°)`** (tại `2.44 GHz` là **`3.65 dBi` tại chính diện `θ = 0°, φ = 280°`**). Nguyên nhân là `5.80 GHz` thuộc **mode bậc cao** bị nhiễu loạn bởi 3 khe DGS bất đối xứng (`Slot A, B` lệch trái/dưới, `Slot C` lệch phải), gây triệt tiêu pha tại `θ = 0°` và đẩy búp chính nghiêng `40°`. Chính bài báo gốc ở `Table 2` cũng ghi nhận búp chính H-plane lệch sang `336°` với `SLL = -0.9 dB`.

### Câu 12. Tại sao tỷ số trước/sau (`FBR`) tại `2.44 GHz` chỉ đạt `4.11 dB` thay vì `15–20 dB`?
**Trả lời:** Ba khe DGS chiếm tổng diện tích `167.1 mm²` (`6.7%` diện tích ground, tương đương `30.3%` diện tích patch `cải tiến`), gây rò điện trường xuống nửa không gian `-Z` và hoạt động như phần tử bức xạ khe phụ (*slot radiator*). Cái giá của việc thu nhỏ patch `19%` và đạt băng kép trên một lớp FR-4 chính là giảm `FBR` xuống ~`4.1 dB` và `Directivity` xuống `5.25 dBi`.

### Câu 13. Vì sao kết quả dung sai `εr ∈ {4.3, 4.4, 4.5}` lại là cảnh báo quan trọng nhất cho sản xuất FR-4?
**Trả lời:** Mô phỏng HFSS thật tại đúng cấu hình chốt (`YB = -5.97 mm, Yf = 6.5 mm`, hội tụ Pass `8/12`) cho thấy chỉ cần `εr` của FR-4 trôi **`±0.1` (`±2.3%`)**:
- `εr = 4.3`: `f₁ = 2.470 GHz (-30.80 dB, BW₁ = 109.25 MHz)`, `f₂ = 5.870 GHz (-19.85 dB, BW₂ = 187.45 MHz)` → Bluetooth tụt còn **`84.4%`**, WLAN tụt còn **`68.7%`**.
- `εr = 4.4`: `f₁ = 2.440 GHz (-33.18 dB, BW₁ = 107.09 MHz)`, `f₂ = 5.800 GHz (-20.49 dB, BW₂ = 186.78 MHz)` → **`100.0% / 100.0%`**.
- `εr = 4.5`: `f₁ = 2.420 GHz (-30.12 dB, BW₁ = 104.85 MHz)`, `f₂ = 5.740 GHz (-21.12 dB, BW₂ = 183.98 MHz)` → Bluetooth tụt còn **`83.2%`**, WLAN tụt còn **`73.4%`**.
Độ tụt đối xứng ở băng Bluetooth (`84.4%` vs `83.2%`) phản ánh biên dự phòng cân đối `+11.78 / +11.82 MHz`. Do đó khi đặt mạch FR-4 thực tế bắt buộc kiểm soát lô vật liệu (FR-4 TG150/TG170) hoặc chuyển sang đế cao tần ổn định `εr` như `Rogers RO4003C`.

### Câu 14. Chuyển sang `Rogers RO4003C` đem lại lợi ích định lượng gì và đánh đổi điều gì?
**Trả lời:** Mô phỏng HFSS thật `RO_Lp262` (`H = 1.524 mm, εr = 3.55, tan δ = 0.0027, Lp = Wp = 26.2 mm`):
- **Lợi ích:** `η_rad` tăng từ `69.36% →` **`92.43%` (`+23.07%`)** tại `2.44 GHz` và từ `64.79% →` **`95.69%` (`+30.90%`)** tại `5.84 GHz`; `Peak Realized Gain` tăng từ `3.65 →` **`5.03 dBi` (`+1.38 dB`)** và `6.02 →` **`7.68 dBi` (`+1.66 dB`)**.
- **Đánh đổi:** Do `tan δ` giảm `7.4` lần nên hệ số `Q` tăng, băng thông `-10 dB` thu hẹp từ `107.09 / 186.78 MHz` xuống **`84.2 / 158.3 MHz`**, diện tích patch tăng nhẹ (`26.2` vs `23.5 mm`) và chi phí vật liệu cao hơn.

### Câu 15. Tại sao `ka = 1.808` (bản `cải tiến`) nhưng `FBW₁` chỉ có `4.39%`, xa giới hạn Chu-Harrington (`97.9%`)?
**Trả lời:** Công thức Chu-Harrington $Q_{\text{Chu}} = (ka)^{-3} + (ka)^{-1}$ áp dụng cho ăng-ten nhỏ về điện (`ka < 1`) lấp đầy toàn bộ hình cầu bán kính `a`. Với bo mạch `50 × 50 × 1.6 mm` (`a = 35.36 mm`), `ka = 1.808 > 1`. Băng thông bị giới hạn chủ yếu bởi **đế cực mỏng** (`h/λ₀ = 0.013`) và `Q` cao của hốc phẳng, không phải giới hạn Chu.

### Câu 16. `Table 4` trong bài báo gốc có những lỗ hổng phương pháp luận nào?
**Trả lời:** Bốn lỗ hổng: (1) chỉ so diện tích `Patch` (`625 mm²`) mà bỏ qua `Ground` (`2500 mm²`, gấp 4 lần); (2) không quy đổi theo `λ₀²` tại tần số thấp nhất (so `mm²` giữa `1.8 GHz` và `3.42 GHz` là khập khiễng); (3) thiếu cột `BW/FBW` và hiệu suất; (4) trộn lẫn `dB` và `dBi`. `Bảng 4.3` của báo cáo đã bổ sung đầy đủ cả `Patch (λ₀²)`, `Ground (λ₀²)` và `FBW₁/FBW₂ (%)`.

### Câu 17. Mô hình `Wave Port` đồng trục trên HFSS 2020 R1 được dựng thế nào để đúng chuẩn `Z0 = 50 Ω`?
**Trả lời:** Lõi đồng `CoaxPin` (`r = 0.65 mm`) xuyên lỗ cắt sạch qua `Substrate` lên chạm `Patch`, bọc điện môi `PTFE` (`r_out = 2.335 mm, εr = 2.1, tan δ = 0.0002`) tạo $Z_0 = \frac{60}{\sqrt{2.1}}\ln\left(\frac{2.335}{0.65}\right) = 52.95\ \Omega$, chuẩn hóa `RenormImp = 50ohm`. Bên ngoài có ống `CoaxOuterWall` PEC dày `0.4 mm` và nắp bích `CoaxCap` PEC dày `1.0 mm` đỡ phía dưới `WavePortSheet` (bắt buộc cho internal Wave Port trong `AirBox`).

### Câu 18. Vì sao không dựng đồng 3D `SolveInside = True` và tại sao chọn `AirPad = 38 mm`?
**Trả lời:** Đồng lá dày `0.02 mm` cực mỏng so với bước sóng `51.7 mm` (`@ 5.8 GHz`); bật `SolveInside` sinh hàng trăm nghìn tứ diện dẹt gây tràn RAM trên laptop `7.8 GB`. Biên **2D `Finite Conductivity (copper)`** vẫn tính chính xác hiệu ứng da ở GHz mà chỉ tốn **`24,633–27,877` tetrahedra** (thực đo `profile.txt`: **`1.113 GB` Adaptive / `3.039 GB` Sweep** cho bản tái dựng và **`1.121 GB` Adaptive / `3.563 GB` Sweep** cho bản cải tiến — an toàn `< 3.6 GB RAM`). `AirPad = 38 mm ≥ λ₀/4` tại `2.0 GHz` (`37.5 mm`).

### Câu 19. Bằng chứng nào xác nhận kết quả hội tụ của hai mô hình đáng tin cậy?
**Trả lời:** Đọc trực tiếp từ `conv.txt` & `profile.txt` của HFSS:
- **gốc (`V11`):** Pass `7/12`, `24,633` tets, `Delta S = 0.01093 < 0.025` (2 pass liên tiếp đạt: `0.01807 → 0.01093`).
- **cải tiến (`YB = -5.97 mm, Yf = 6.5 mm`):** Pass `8/12`, `27,877` tets, `Delta S = 0.01458 < 0.025` (2 pass liên tiếp đạt: `0.01869 → 0.01458`).
Cả hai Interpolating sweep đều `Converged and is passive`.

### Câu 20. Nếu sản xuất thực tế một sản phẩm thương mại từ đề tài này, lộ trình tối ưu bạn đề xuất là gì?
**Trả lời:** Gồm 3 bước: (1) Dùng **Rogers RO4003C** (`h = 1.524–2.0 mm`) hoặc FR-4 TG170 kiểm soát `εr` kèm dự phòng stub cắt tinh chỉnh (*trimming*) bù lệch `±30 MHz`; (2) Thiết kế lại cặp khe DGS đối xứng qua trục Y để kéo búp chính `5.8 GHz` từ `θ = 40°` về gần thẳng góc `θ = 0°` nếu cần tính định hướng; (3) Gia công kiểm thử VNA sau hiệu chuẩn SOLT, dùng mũi khoan đúng `1.3 mm` (tránh lặp lại lỗi `1.5 mm` của bài báo gốc) và kiểm tra thực địa bằng cặp module thu phát Bluetooth/Wi-Fi.
