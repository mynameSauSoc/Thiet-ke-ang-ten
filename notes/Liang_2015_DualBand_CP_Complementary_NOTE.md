# 📡 GHI CHÚ PHÂN TÍCH BÀI BÁO ĂNG-TEN (Ghi chú 2 chiều)

> **Cách dùng:** Cột trái = *bài báo nói gì* (khách quan, có nhãn nguồn). Cột phải = *bạn nghĩ gì* (phản biện, kinh nghiệm mô phỏng, câu hỏi).
> Nhãn nguồn: `[P tr.N / Fig.X / Table N / Eq.N]` · `[TÍNH]` · `[ĐỌC ĐỒ THỊ ≈]` · `[SUY LUẬN]` · `[BÀI KHÔNG CHO]`

---

## 0. Thông tin chung

| Mục | Nội dung |
|---|---|
| Tiêu đề | A Dual-Band Circularly Polarized Complementary Antenna `[P tr.1]` |
| Tác giả / Năm | Weilong Liang, Yong-Chang Jiao (Senior Member, IEEE), Yuchen Luan, Chao Tian / 2015 `[P tr.1]` |
| Tạp chí / Hội nghị | IEEE Antennas and Wireless Propagation Letters (AWPL), Vol. 14, pp. 1153–1156, 2015 `[P tr.1–4]` |
| DOI / File | `10.1109/LAWP.2015.2392787` `[P tr.1]` · `D:\Thiết kế ăng ten\A_Dual-Band_Circularly_Polarized_Complementary_Antenna (Lê Hải Nam).pdf` |
| Loại ăng-ten | Ăng-ten bù (complementary printed antenna): monopole bán nguyệt + phần kim loại bù nối mass, thêm stub/khe điều chỉnh `[P tr.1, Abstract & Sec. II]` |
| Phân cực | Phân cực tròn hai chiều (bidirectional CP), hai chiều xoay ngược nhau: RHCP ở băng thấp (~2.4 GHz) và LHCP ở băng cao (~5.4 GHz) theo hướng $+z$ `[P tr.2 & tr.4, Fig. 12]` |
| Ứng dụng | Thông tin không dây băng kép / phân cực tròn hai chiều: WLAN trong nhà tốc độ cao, trạm gốc vi tế bào (microcellular), RFID, hầm mỏ/cầu/đường hầm `[P tr.1, Sec. I]` |
| Ngày đọc | 2026-12-15 |
| Phần mềm / Mục tiêu | ANSYS HFSS 2020 R1 · Hiểu sâu nguyên lý, tự dựng mô phỏng lại, viết lại được báo cáo |
| Trạng thái module | ☑ M1 ☑ M2 ☑ M3 ☑ M4 ☑ M5 (HOÀN THÀNH 5/5!) |

---

## 1. Bản đồ tổng quan (Module 1)

**Tóm tắt 4 dòng**
1. *Vấn đề cũ:* Các ăng-ten phân cực tròn (CP) băng kép trước đây hoặc dùng cấu trúc patch xếp chồng 2 lớp nên dày/cồng kềnh `[P tr.1, Sec. I, ref. [2]–[3]]`, hoặc dùng mạng tiếp điện (feeding network) phức tạp tốn diện tích `[P tr.1, Sec. I]`; trong khi ăng-ten bù truyền thống chỉ phát phân cực tuyến tính (linearly polarized) `[P tr.1, Abstract]`.
2. *Giải pháp mới:* Dùng ăng-ten bù 1 lớp (monopole bán nguyệt mặt trên + phần kim loại bù nối mass mặt dưới) để tạo sẵn 2 băng tần tuyến tính, rồi gắn thêm các mấu/khe điều chỉnh hình chữ nhật và hình chữ L (rectangular & L-shaped stubs/slots) để xoay dòng điện bề mặt thành phân cực tròn ở cả 2 băng `[P tr.1, Abstract & Sec. I–II]`.
3. *Kết quả chính:*
   - **IMBW mô phỏng (`|S11| ≤ −10 dB`):** Băng 1 = 400 MHz quanh 2.5 GHz (2.30–2.70 GHz, FBW = 16.00% `[TÍNH]`); Băng 2 = 2000 MHz quanh 5.8 GHz (4.80–6.80 GHz, FBW = 34.48% `[TÍNH]`) `[P tr.1, Abstract]`.
   - **IMBW đo thực tế:** Băng 1 = 210 MHz quanh 2.48 GHz (2.375–2.585 GHz, FBW = 8.47% `[TÍNH]`); Băng 2 = 2630 MHz quanh 5.5 GHz (4.185–6.815 GHz, FBW = 47.82% `[TÍNH]`) `[P tr.4, Sec. IV]`.
   - **3-dB ARBW mô phỏng:** Băng 1 = 40 MHz quanh 2.41 GHz (2.39–2.43 GHz, FBW = 1.66% `[TÍNH]`); Băng 2 = 640 MHz quanh 5.38 GHz (5.06–5.70 GHz, FBW = 11.90% `[TÍNH]`) `[P tr.1, Abstract]`.
   - **Gain đo thực tế:** < 2 dBic ở băng thấp; tăng từ 1.3 dBic đến 4.5 dBic ở băng cao `[P tr.4, Sec. IV]`.
   - **Hiệu suất bức xạ ($\eta_{\text{rad}}$):** `[BÀI KHÔNG CHO]`.
   - **Kích thước:** Vật lý $42 \times 30 \times 0.8\ \text{mm}^3$ trên đế FR-4 ($\varepsilon_r = 4.4$, $\tan\delta = 0.02$) `[P tr.1, Sec. II]` = $0.322 \times 0.230 \times 0.006\ \lambda_0$ tại $2.30\ \text{GHz}$ (hoặc $0.338 \times 0.241 \times 0.006\ \lambda_0$ tại $2.41\ \text{GHz}$; $ka = 1.293$ @ $2.39\ \text{GHz}$) `[TÍNH]`.
4. *Giá trị ứng dụng:* Nhắm tới các hệ thống không dây băng kép 2.4 GHz / 5 GHz (đặc biệt là WLAN trong nhà, RFID, truyền thông hầm/cầu) cần ăng-ten phẳng, rẻ tiền (FR-4 1 lớp), không cần mạch chia pha phức tạp và phát sóng phân cực tròn ra cả 2 mặt (bidirectional) `[P tr.1, Sec. I]`.

**Xương sống lập luận:** Gắn cặp stub & khe chữ nhật/chữ L lên ăng-ten bù bán nguyệt → tạo thêm thành phần dòng điện bề mặt theo trục $y$ làm vector dòng điện tổng xoay tròn (ngược chiều kim đồng hồ ở 2.4 GHz, cùng chiều kim đồng hồ ở 5.4 GHz) → biến ăng-ten tuyến tính 2 băng thành ăng-ten phân cực tròn 2 băng (RHCP @ 2.4 GHz, LHCP @ 5.4 GHz) mà ít làm hỏng phối hợp trở kháng → chứng minh bằng phân bố dòng điện (Fig. 2–3), so sánh $S_{11}$ & AR có/không có stub (Fig. 4–5), và kết quả đo thực tế (Fig. 10–12).

**Từ khóa kỹ thuật (16 từ khóa — đầu vào cho Module 2):**
- *Cấu trúc:* Complementary antenna (ăng-ten bù), printed monopole (ăng-ten đơn cực in), microstrip feed line (đường tiếp điện vi dải 50 Ω), ground plane (mặt phẳng đất/mass), adjusting stub (mấu điều chỉnh), slot (khe khoét), FR-4 substrate (đế điện môi FR-4).
- *Hiện tượng vật lý:* Resonance / Dual-band (cộng hưởng / băng kép), surface current distribution (phân bố dòng điện bề mặt), circular polarization — RHCP & LHCP (phân cực tròn quay phải & quay trái), bidirectional radiation (bức xạ hai chiều).
- *Chỉ số hiệu năng:* Impedance bandwidth / $S_{11}$ (băng thông trở kháng / hệ số phản xạ), Axial Ratio — AR & 3-dB ARBW (tỷ số trục & băng thông phân cực tròn 3 dB), Gain in dBic (độ lợi theo chuẩn đẳng hướng phân cực tròn), Radiation pattern (giản đồ bức xạ).
- *Đo đạc:* Prototype fabrication (chế tạo mẫu thử), simulated vs. measured (mô phỏng so với đo thực tế).

---

## 2. Ghi chú 2 chiều theo từng mục bài báo

| 📘 TÓM TẮT KỸ THUẬT (bài báo nói gì) | 🧠 PHẢN BIỆN & KINH NGHIỆM MÔ PHỎNG (tôi nghĩ gì) |
|---|---|
| **I. Introduction** `[P tr.1]` — Nêu nhu cầu ăng-ten phẳng, gọn, 1 nguồn tiếp điện, phân cực tròn hai chiều (bidirectional CP) cho WLAN/RFID/hầm. Chê patch xếp chồng `[2]–[3]` quá dày và mạng tiếp điện cồng kềnh. Đề xuất ăng-ten bù gắn stub/khe. | Chưa có bảng so sánh (Comparison Table) với các bài `[2]–[10]`! Đây là điểm cần soi kỹ ở Module 4. |
| **II. Design of the Proposed Antenna** `[P tr.1–2]` — Đế FR-4 ($\varepsilon_r=4.4, \tan\delta=0.02, 42\times 30\times 0.8\text{ mm}^3$). Phân tích dòng bề mặt ở 4 pha ($0^\circ, 90^\circ, 180^\circ, 270^\circ$) tại 2.4 GHz (RHCP) và 5.4 GHz (LHCP) ở Fig. 2–3. So sánh có/không có stub ở Fig. 4–5. | Có một số kích thước hình học trên Fig. 1(a) chưa ghi đầy đủ (vd: bề rộng đường microstrip 50 Ω, độ rộng khe...) → sẽ bóc tách & kiểm chứng ở Module 3. Có 1 điểm cộng hưởng phụ ở 3.8 GHz nhưng AR xấu nên tác giả bỏ qua `[P tr.2]`. |
| **III. Parameter Study** `[P tr.3]` — Khảo sát 2 tham số chính: chiều dài stub chữ L ($W_1$, Fig. 6–7, chọn $W_1 = 13.85\text{ mm}$) và bề rộng stub chữ nhật ($L_2$, Fig. 8–9, chọn $L_2 = 1\text{ mm}$). | Chỉ quét 2 tham số; cần lưu ý nhãn $W_1$ trong hình Fig. 1(a) và chữ trong bài (gọi là "L-shaped stubs length") để không dựng nhầm ở HFSS! |
| **IV. Results and Discussion** `[P tr.3–4]` — Chế tạo và đo $S_{11}$ (Fig. 10), AR & Gain (Fig. 11), giản đồ bức xạ tại 2.4 GHz & 5.4 GHz (Fig. 12). Băng thấp IMBW đo hẹp đi gần một nửa (400 → 210 MHz). | Không báo cáo hiệu suất bức xạ ($\eta_{\text{rad}}$). Gain băng thấp < 2 dBic khá thấp (có thể do suy hao FR-4 + phát hai chiều). Băng thông AR băng thấp rất hẹp (40 MHz = 1.66%). |
| **V. Conclusion** `[P tr.4]` — Tóm lại kết quả mô phỏng (400 MHz @ 2.5 GHz, 2000 MHz @ 5.8 GHz; ARBW 40 MHz @ 2.41 GHz, 640 MHz @ 5.38 GHz) và khẳng định đo đạc khớp tốt. | Khá ngắn gọn, nhắc lại số liệu mô phỏng thay vì số liệu đo trong câu kết! |

---

## 3. Khái niệm đã học (Module 2)

| Khái niệm | Hiểu theo kiểu đời thường | Vai trò trong bài | Bỏ đi thì hỏng gì | Tự tin (1–5) |
|---|---|---|---|---|
| **Bước sóng $\lambda_0, \lambda_g$** | Bước chân trên đường nhựa ($\lambda_0$) vs trên bãi cát FR-4 ($\lambda_g$ ngắn lại) | Dùng FR-4 ($\varepsilon_r=4.4$) thu gọn kích thước còn $42\times 30\text{ mm}$ `[P tr.1]` | Ăng-ten phải to gần gấp đôi ở 2.4 GHz | |
| **Phối hợp trở kháng & $S_{11}$** | Nối 2 ống nước bằng cỡ ($50\ \Omega$) để $\ge 90\%$ nước đi qua ($|S_{11}| \le -10\text{ dB}$) | Đường vi dải $50\ \Omega$ truyền năng lượng vào 2 băng 2.5 & 5.8 GHz `[P tr.1, Fig. 4]` | Sóng dội ngược, phát yếu | |
| **Ăng-ten bù (Complementary)** | Con dấu (đồng mặt trên) + Vết mực rỗng (khe mặt dưới) ghép âm–dương | Tạo sẵn 2 băng tần phẳng 1 lớp & phát 2 chiều ổn định `[P tr.1, Sec. I]` | Mất cấu trúc băng kép gọn nhẹ 1 lớp | |
| **Phân cực tròn (CP) & AR** | Quay dây thừng thành vòng tròn (2 phương vuông góc, biên độ bằng nhau, lệch pha $90^\circ$); đạt chuẩn khi $AR \le 3\text{ dB}$ | Chống mất sóng khi xoay máy thu; đạt RHCP @ 2.4 GHz & LHCP @ 5.4 GHz `[P tr.2]` | Xoay máy thu $90^\circ$ là mất sóng | |
| **Mấu/Khe chữ L ($W_1$) & chữ nhật ($L_2$)** | "Cánh lái" bẻ thêm dòng điện chạy ngang (trục $y$) để dòng tổng $J_s$ xoay tròn | Tạo dòng xoay ngược kim đồng hồ @ 2.4 GHz (RHCP) và cùng kim đồng hồ @ 5.4 GHz (LHCP) `[P tr.2, Fig. 2–3]` | $S_{11}$ vẫn còn 2 băng, nhưng $AR > 5\text{–}25\text{ dB}$ → **mất sạch CP** `[P tr.3, Fig. 5]` | |

**Cơ chế hoạt động của ăng-ten này:**
- Khung ăng-ten bù bán nguyệt (mặt trên đồng + mặt dưới khe bù) tạo sẵn **2 băng tần phân cực tuyến tính**.
- Thêm cặp mấu/khe chữ L ($W_1$) và chữ nhật ($L_2$) tạo thêm dòng điện trục $y$ lệch pha $90^\circ$: ở **2.4 GHz** dòng tổng $J_s$ xoay **ngược chiều kim đồng hồ** $\rightarrow$ **RHCP** (`Fig. 2`); ở **5.4 GHz** dòng tổng $J_s$ xoay **cùng chiều kim đồng hồ** $\rightarrow$ **LHCP** (`Fig. 3`).

```mermaid
flowchart LR
  A["Ăng-ten bù bán nguyệt<br/>+ Mấu/Khe chữ L (W1) & chữ nhật (L2)"] --> B["Tạo dòng trục y lệch pha 90°<br/>Js xoay CCW @ 2.4 GHz / CW @ 5.4 GHz"] --> C["IMBW 400 & 2000 MHz<br/>RHCP @ 2.41 GHz / LHCP @ 5.38 GHz"]
```

---

## 4. Simulation Blueprint (Module 3)

**Phần mềm:** ☑ HFSS ☐ CST  **Phiên bản:** ANSYS HFSS 2020 R1

### 4.1 Vật liệu
| Thông số | Giá trị | Nguồn |
|---|---|---|
| Đế (tên) | FR-4 epoxy | `[P tr.1, Sec. II]` |
| εr | 4.4 | `[P tr.1, Sec. II]` |
| tanδ | 0.02 | `[P tr.1, Sec. II]` |
| h (mm) (`H_sub`) | 0.8 | `[P tr.1, Sec. II]` (đổi tên `h` → `H_sub` trong HFSS tránh trùng biến nội bộ) |
| Đồng (µm) | 2D Perfect E (hoặc 35 µm copper) | `[BÀI KHÔNG CHO]` → `[SUY LUẬN]` |
| Kích thước đế W×L (mm) | 30 × 42 | `[P tr.1, Sec. II]` |

### 4.2 Kích thước hình học chính
| Ký hiệu | Giá trị (mm) | Mô tả | Nguồn | Độ nhạy |
|---|---|---|---|---|
| `R` (`R_semi`) | 12.0 | Bán kính bán nguyệt (tâm 0, 26 mm); đổi tên `R` → `R_semi` trong HFSS | `[P tr.2, Fig. 1(a)]` | Cao |
| `Wf` | 1.53 (1.5) | Bề rộng đường vi dải 50 Ω | `[TÍNH]` (`ms50 4.4 0.8`) | Cao |
| `W1` | 13.85 | Chiều dài khe chữ L bên phải | `[P tr.3, Sec. III-A]` | Rất cao |
| `L2` | 1.0 | Bề rộng mấu/khe chữ nhật | `[P tr.3, Sec. III-B]` | Cao |
| `W_stub` | 3.0 | Chiều dài mấu/khe chữ nhật | `[P tr.2, Fig. 1(a)]` | TB |
| `W_slot_L` | 12.85 | Chiều dài khe ngang bên trái | `[P tr.2, Fig. 1(a)]` | Cao |
| `H_gnd_L / R` | 12.0 / 13.0 | Khoảng cách từ đáy lên khe trái / phải | `[P tr.2, Fig. 1(a)]` | TB |
| `s_gap` | 1.0 | Bề rộng các khe hẹp | `[P tr.2, Fig. 1(a)]` | Cao |
| `L1` | 11.5 | Khoảng dọc giữa khe trái và mấu L2 | `[TÍNH]` từ hình học | Thấp |

### 4.3 Tiếp điện & thiết lập HFSS 2020 R1 (đồng bộ đúng bản đã chạy thực tế)
| Mục | Thiết lập | Ghi chú |
|---|---|---|
| Kiểu feed | 50-Ω microstrip | Cạnh đáy `y = 0`, mặt trên `z = H_sub = 0.8 mm` |
| Port | Lumped Port `P1` (`50 Ω`) | Tấm `PortSheet` (`1.53 × 0.8 mm`) tạo bằng `CreatePolyline`, `["NAME:Modes", ...]`, `IntLine` số thực từ `(-0.765, 0, 0)` lên `(-0.765, 0, 0.8 mm)` |
| Biên bức xạ | Radiation (`AirBox`) | Offset `AirPad = 38 mm` ($\ge \lambda_0/4 = 37.5\ \text{mm}$ @ 2.0 GHz), bọc cả 6 phía |
| Dải quét | 3 dải: `Sweep_S11` (`2–7 GHz`, Interp `0.01 GHz`), `Sweep_FF_Low` (`2.20–2.70 GHz`, Discrete `0.02 GHz`), `Sweep_FF_High` (`4.80–6.00 GHz`, Discrete `0.05 GHz`) | Tối ưu độ phân giải 20 MHz cho đáy AR băng thấp |
| Mesh / hội tụ | Solution Freq = **5.8 GHz**, Max Passes = 12, ΔS = 0.025, `PercentRefinement = 25%` | Ép lưới `MaxLength = 1.4 mm` trên `Top_Patch, Ground` → hội tụ `45,227` tets (`1.87 GB` RAM) |

### 4.4 Parametric sweep (đã chạy thật — `Liang2015_Parametric_Suite.aedt`)
| Tham số | Dải quét | Bước | Dự đoán xu hướng | Kết quả thực tế của tôi |
|---|---|---|---|---|
| `NoStub` (đối chứng) | Có vs Không stub/slot | — | S11 giữ 2 băng, mất CP cả 2 băng | Băng 1 `S11`: `2.527–3.206 GHz` (`679 MHz`, không còn đỉnh phụ `3.80 GHz`!). `AR_Low` = `19.53–20.2 dB` (mất sạch CP!). **Phát hiện bất ngờ:** `AR_High` vẫn đạt `1.12 dB @ 5.40 GHz` (`5.121–5.722 GHz`, `600 MHz`) — khác khẳng định `Fig. 5` của bài (`~4.7 dB`) |
| `Wf` | `1.53, 1.85, 2.15, 2.45 mm` | `~0.3 mm` | Đổi trở kháng đường feed để tối ưu phối hợp băng thấp | `1.53 mm` tối ưu nhất (`2.429–2.724 GHz`, `-13.28 dB`); `1.85 mm` hẹp còn `2.455–2.592` (`-10.58 dB`); `2.15 mm` mất băng thấp `< -10 dB` (`-9.42 dB`); `2.45 mm` tụt xuống `2.265–2.343 GHz` (`77 MHz`) |
| `W1` | `12.00, 13.00, 13.85, 14.50 mm` | `0.5–1.0 mm` | Tăng `W1` → băng trở kháng dịch xuống tần thấp & rộng hơn | Đúng xu hướng! Đáy `AR_Low` dịch xuống `2.64 → 2.52 → 2.42 → 2.34 GHz`. Ở `12.00`/`13.00 mm` `S11` băng thấp chưa chạm `-10 dB` (`-7.20` / `-9.60 dB`); `13.85 mm` đạt cân bằng `IMBW` & `ARBW`; `14.50 mm` mở `IMBW` băng thấp `401 MHz` (`2.311–2.711 GHz`) nhưng `AR_Low` tăng lên `3.96 dB` |
| `L2` | `0.50, 1.00, 1.50, 3.00 mm` | `0.5–1.5 mm` | Tăng `L2` → cả 2 băng cộng hưởng & AR dịch lên tần cao | Đúng xu hướng! Đỉnh `S11` băng thấp dịch `2.50 → 2.54 → 2.58 → 2.64 GHz` (nhưng `IMBW` thu hẹp `411 → 294 → 245 → 120 MHz`); đáy `AR_Low` dịch `2.34 → 2.42 → 2.46 → 2.58 GHz`; `AR_High` dịch `5.20 → 5.30 → 5.40 GHz` (rộng `770 → 678 → 561 → 374 MHz`) |

### 4.5 Đối chiếu kết quả (Đã chạy thật trên ANSYS HFSS 2020 R1 — 45,227 phần tử)
| Thông số | Bài báo (mô phỏng) | Bài báo (đo) | Tôi mô phỏng (HFSS 2020 R1) | Lệch (vs Sim bài) | Giải thích |
|---|---|---|---|---|---|
| f0 / IMBW băng 1 | 2.50 GHz (400 MHz) | 2.48 GHz (210 MHz) | **2.577 GHz (294 MHz: 2.429–2.724)** | **+3.08%** | `Wf = 1.53 mm` suy luận + Lumped port (không SMA) khiến `Zin @ 2.41 GHz = 54.9 - j38.8 Ω` |
| f0 / IMBW băng 2 | 5.80 GHz (2000 MHz) | 5.50 GHz (2630 MHz) | **5.750 GHz (1562 MHz: 4.969–6.531)** | **-0.86%** | Khớp rất sát (< 1%)! Có cộng hưởng phụ sâu `-29.65 dB` tại `3.80 GHz` |
| 3-dB ARBW băng 1 | 2.41 GHz (40 MHz) | *(không ghi số)* | **2.420 GHz (59 MHz: 2.391–2.449)** | **+0.41%** | Khớp cực chuẩn (< 0.5%)! Min AR = `1.73 dB`, XPD = `20.04 dB` (RHCP) |
| 3-dB ARBW băng 2 | 5.38 GHz (640 MHz) | *(không ghi số)* | **5.335 GHz (678 MHz: 4.996–5.674)** | **-0.84%** | Khớp cực chuẩn (< 1%)! Min AR = `0.96 dB`, XPD = `25.19 dB` (LHCP) |
| Gain đỉnh | ~1.5 / ~4.5 dBic | < 2 / 1.3–4.5 dBic | **0.97 dBic** (B1) / **3.26 dBic** (B2) | -0.5 to -1.2 dB | Do `RealizedGain` trừ mismatch + búp chính hơi nghiêng khỏi `θ = 0°` |

### 4.6 Nhật ký lỗi mô phỏng & cách sửa
| Ngày | Hiện tượng | Nguyên nhân | Cách sửa |
|---|---|---|---|
| 16/12/2026 | `Error executing script in D:\Th?t k?...` | IronPython 2.7 của HFSS 2020 R1 lỗi đường dẫn có dấu tiếng Việt | Chuyển toàn bộ script và `.aedt` sang thư mục không dấu `D:\HFSS_Sim\` |
| 16/12/2026 | `Can not create property named 'R'` | Biến 1 ký tự `R` trùng biến nội bộ HFSS | Đổi `R` → `R_semi`, `h` → `H_sub` |
| 16/12/2026 | `A block func...` & `Length of port lines must be > 0` | `AssignLumpedPort` cần `["NAME:Modes", ...]` và tọa độ số thực cho `IntLine` | Sửa đúng cú pháp `["NAME:Modes", ...]` và dùng `"-0.765mm"`, `"0.8mm"` |
| 16/12/2026 | `Out of memory` ở Adaptive Pass 2 (`216,406` tets) | Lưới seed `0.5 mm` toàn bề mặt làm quá tải laptop 7.8 GB RAM | Đổi `MaxLength = 1.4 mm`, `AirPad = 38 mm` → hội tụ mượt ở `45,227` tets (`1.87 GB` RAM) |
| 16/12/2026 | `ExportImageToFile` bị cắt khi chạy `-iconic` | Cửa sổ thu nhỏ `-iconic` làm tràn buffer ảnh offscreen của HFSS | Xuất CSV và vẽ đối chiếu trực tiếp bằng Python (`sim_verify_*.png`) |

---

## 5. Phản biện (Module 4)

| # | Câu hỏi phản biện | Bằng chứng trong bài | Nhận định của tôi |
|---|---|---|---|
| 1 | Mô phỏng vs đo có thực sự "khớp tốt"? | Băng thấp IMBW tụt 400 → 210 MHz (`-47.5%` `[TÍNH]`); băng cao tâm dịch 5.8 → 5.5 GHz (`-5.17%` `[TÍNH]`) `[P tr.4]` | Sai lệch lớn do FR-4 dung sai $\varepsilon_r$, SMA & cáp đo; bài giải thích quá sơ sài, thậm chí viết nhầm hướng dịch băng cao |
| 2 | Có thực sự "compact" về mặt vật lý? | $42\times 30\times 0.8\text{ mm}^3 = 0.322\times 0.230\ \lambda_0$ @ 2.3 GHz; $ka = 1.293$ `[TÍNH]` | Khá gọn cho ăng-ten phẳng 1 lớp (tính cả mass), hợp lý về vật lý (không vi phạm giới hạn Chu) |
| 3 | Băng CP hiệu dụng có đủ dùng Wi-Fi? | `IMBW ∩ ARBW` băng thấp chỉ `40 MHz` (`2.39–2.43 GHz`, 1.66%) `[P tr.1, TÍNH]` | Chưa phủ hết 83.5 MHz của Wi-Fi 2.4 GHz → cơ hội cực tốt để làm đề tài cải tiến mở rộng ARBW! |
| 4 | Gia công PCB có khả thi không? | FR-4 1 lớp, 0 via, khe nhỏ nhất `1 mm` `[P tr.1–2]` | Rất rẻ và dễ gia công, nhưng vì ARBW băng thấp hẹp (40 MHz) nên khá nhạy sai số ăn mòn |
| 5 | Bảng so sánh có công bằng không? | `[BÀI KHÔNG CHO]` — hoàn toàn không có Comparison Table | Lỗ hổng lớn nhất về lập luận khoa học |

**Điểm yếu / thông số bị giấu:**
- Không báo cáo hiệu suất bức xạ ($\eta_{\text{rad}}$).
- Không ghi số liệu đo 3-dB ARBW bằng chữ; không có bảng so sánh với `[2]–[10]`.
- Thiếu `Wf`, `L1`, độ dày đồng và tên phần mềm mô phỏng.
- Bỏ qua cộng hưởng phụ mạnh `-19 dB` tại `3.8 GHz`.

**Chấm điểm bài báo (/10):** Novelty 1.5 · Rigor 1.0 · Reproducibility 1.0 · Presentation 1.0 · Practicality 1.5 → **Tổng 6.0 / 10**

**Nhận xét kiểu reviewer:** Major Revision (yêu cầu bổ sung bảng so sánh chuẩn hóa $\lambda_0$, báo cáo $\eta_{\text{rad}}$ & số đo AR, giải thích kỹ độ lệch `-47.5%` IMBW băng thấp và sửa lỗi ngữ pháp/thiếu từ *bandwidth* ở Conclusion).

---

## 6. Ngân hàng câu tiếng Anh (Module 5)

| Chức năng | Câu gốc trong bài `[P tr.N]` | Mẫu tổng quát | Ví dụ tôi tự đặt |
|---|---|---|---|
| Mô tả cấu trúc | *"The antenna is printed on an FR-4 dielectric substrate with $\varepsilon_r=4.4, \tan\delta=0.02, 42\times 30\times 0.8\text{ mm}^3$."* `[P tr.1]` | `The proposed antenna is printed on a [substrate] with εr = ..., tanδ = ..., overall dimensions of ..., and a thickness of ... mm.` | *(Điền sau khi làm bài tập)* |
| Giải thích cơ chế | *"As time changes, the predominant surface current turns in anticlockwise direction... RHCP."* `[P tr.2]` | `As the phase progresses from 0° to 270°, the dominant surface current rotates [CCW/CW], indicating [RHCP/LHCP] radiation in the +z direction.` | |
| Mô tả S11 | *"The measured impedance bandwidths are 210 MHz centered at 2.48 GHz and 2630 MHz centered at 5.5 GHz."* `[P tr.4]` | `The measured −10-dB impedance bandwidths are [fL–fH] GHz ([FBW%]) and ..., respectively.` | |
| Mô tả AR / Gain | *"The measured antenna gain is below 2 dBic at lower band and rises from 1.3 dBic to 4.5 dBic at upper band."* `[P tr.4]` | `The measured 3-dB AR bandwidths cover ..., completely enclosed within the IMBW. The peak realized gain reaches ... dBic.` | |
| Biện luận sai lệch | *"The difference between measured and simulated results may be attributed to environment effect and manufacturing tolerances."* `[P tr.4]` | `The slight discrepancy (Δf = X%) is mainly attributed to fabrication tolerances, substrate permittivity variation, and SMA connector effects.` | |

**Bài tập & điểm:**
| Lần | Đề bài | Điểm | Lỗi chính | Bài học |
|---|---|---|---|---|
| 1 | Đề A — Viết đoạn *"In this letter..."* cho ý tưởng cải tiến Rogers RO4003C | 6.5 / 10 | Ghép nhầm nội dung Sec. II–IV vào 1 đoạn Intro; còn chỗ trống `[...]`; lỗi chính tả `impendance bandwith`; lặp `Rogers RO4003C` | Mỗi đoạn chỉ làm 1 nhiệm vụ (Intro chỉ giới thiệu tổng quan 4–5 câu, không nhồi Fig./parametric vào); luôn định nghĩa viết tắt lần đầu `axial ratio (AR)` |

---

## 7. Bài học rút ra & ý tưởng nghiên cứu tiếp

- **3 điều quan trọng nhất tôi học được:**
  1. Ăng-ten bù 1 lớp (monopole bán nguyệt + khe bù trên mass) tạo sẵn 2 băng tuyến tính; chỉ cần thêm mấu/khe ($W_1, L_2$) làm dòng $J_s$ xoay tròn (nhờ lệch pha $\pm 90^\circ$ giữa thành phần dọc & ngang) để đạt dual-band dual-sense CP.
  2. Băng CP thực sự dùng được = **giao** của `IMBW (|S11| ≤ −10 dB)` và `ARBW (AR ≤ 3 dB)`; thiết lập HFSS 2020 R1 băng kép bắt buộc đặt *Solution Frequency* ở băng cao (`5.8 GHz`) và *AirBox* tính theo $\lambda_0/4$ ở tần số thấp nhất (`2.0 GHz`).
  3. Phản biện bài báo phải kiểm chứng bằng số (`antenna_calc.py`): soi độ lệch mô phỏng–đo, hiệu suất $\eta_{\text{rad}}$, tính tái lập và bảng so sánh.
- **Ý tưởng cải tiến & bộ kiểm chứng `Goal_Verification_Suite.aedt` (ĐÃ CHẠY THẬT với `AssignFiniteCond copper`, `BasisOrder = −1`, `MaxDeltaS = 0,015`, `AirPad = 42 mm`, cầu `5° × 5°`):**
  - **Lưu ý xoay trục `90°`:** `x_HFSS = +y_Liang`, `y_HFSS = −x_Liang`, `z_HFSS = +z_Liang` (`det = +1`, bảo toàn cực `+z` RHCP/LHCP, nhưng `xoz/yoz` đổi tên tương ứng với `Fig. 12` bài gốc).
  - **`FR4_Copper_Ref` (baseline đồng thật):** `46.340` tets, `MaxMagDeltaS = 0,00222`, `IMBW B1 = 2,416–2,724 GHz (308,4 MHz)`, `ARBW B1 = 2,378–2,446 GHz (68,2 MHz)`, `IMBW ∩ ARBW B1 = 30,7 MHz`, `η_rad = 83,28 %` (B1) / `91,79 %` (B2) @ ARmin, `PeakRG = 1,18 / 3,59 dBi`.
  - **`FR4_NoStub_True` (cắt đúng mặt đất trái về `y = 12 mm`, sửa lỗi `H_base = 14 mm`):** `IMBW B1 = 2,371–3,005 GHz (634,3 MHz)`, không còn đỉnh `3,81 GHz`; `AR_Low = 20,36–20,57 dB` (thuần LP!); `AR_High = 4,800–5,531 GHz (min 0,36 dB @ 5,10 GHz, XPD = 33,68 dB, giao 519,1 MHz)`.
  - **`RO_v3` (Rogers RO4003C — Design `Dk = 3,55`, `tanδ = 0,0027`, `h = 0,813 mm`, `31,2 × 43,5 mm`, `W1 = 14,45`, `L2 = 1,15`, `Wf = 1,82 mm`):** `47.351` tets, `MaxMagDeltaS = 0,00175`, **`η_rad = 94,29–98,21 %` (B1, `95,25 %` @ `2,42 GHz`, `+11,97` đpt) và `99,11–99,89 %` (B2, `99,49 %` @ `5,25 GHz`, `+7,70` đpt)** — **chặt chẽ `< 100 %`!** `PeakRG = 1,68 / 3,77 dBi (+0,50 / +0,18 dB)`. `ARBW B1 = 2,394–2,471 GHz (77,0 MHz, min 0,86 dB, XPD = 26,17 dB)`; `IMBW ∩ ARBW B1 = 26,6 MHz` (`2,445–2,471 GHz`, 100 % trong Wi-Fi 2,4 GHz); `IMBW ∩ ARBW B2 = 347,1 MHz` (`5,281–5,628 GHz`).
  - **`RO_v3b` (`W1 = 14,20`, `L2 = 1,25 mm`):** `ARBW B1 = 2,440–2,525 GHz (85,0 MHz, min 0,28 dB, XPD = 36,00 dB)`, nhưng `S11` B1 yếu (`−10,29 dB @ 2,58 GHz`) nên không giao `IMBW ∩ ARBW` ở B1.
  - **Đã xuất:** Đồ án HUST chuẩn Word OMML (`DO_AN_TOT_NGHIEP_ANG_TEN_CP_BANG_KEP_HUST.docx`) + Bảng SOTA đã xác minh (`D:\HFSS_Sim\sota_verified.md`).
