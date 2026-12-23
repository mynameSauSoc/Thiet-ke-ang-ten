# 📓 NHẬT KÝ DẠY & SỬA LỖI — BÀI 01: CƠ CHẾ BỨC XẠ, TRỞ KHÁNG VÀO, PHỐI HỢP TRỞ KHÁNG & HIỆU SUẤT

> **Mục đích file này:** Lưu lại trung thực toàn bộ quá trình học thử từ con số 0, các lỗi sai tinh vi mà Giáo viên trưởng bắt tận gốc, và cách Trợ lý Giáo viên **băm nhỏ giáo trình + vẽ thêm hình gỡ rối** để đưa học sinh tiến từ mức cơ bản lên chuẩn **10/10 không tì vết (Kỹ sư RF/Anten Viettel 20 triệu)**.

---

## 📊 Bảng theo dõi các vòng sát hạch

| Vòng | Đề kiểm tra | Điểm số | Trạng thái | Ghi chú chính |
| :---: | :--- | :---: | :---: | :--- |
| **Vòng 1** | [Bai_01_DeKiemTra.md](./Bai_01_DeKiemTra.md) | **8.25 / 10.0** | ❌ **CHƯA PASS** | Tính toán cơ bản đúng, nhưng vướng 4 lỗ hổng tư duy vật lý chuẩn Viettel |
| **Vòng 2** | [Bai_01_DeKiemTra_Vong2.md](./Bai_01_DeKiemTra_Vong2.md) | **10.0 / 10.0** | ✅ **PASS (KHÔNG TÌ VẾT)** | Khắc phục 100% 4 lỗ hổng Vòng 1, đạt chuẩn Kỹ sư RF Viettel 20 triệu |

---

## 🔎 CHI TIẾT VÒNG 1 (Điểm: 8.25 / 10.0 — CHƯA PASS)

### Tóm tắt bài làm của Học sinh (Vòng 1)
- **Điểm mạnh đã làm tốt:**
  - Nắm được hình ảnh cơ chế bức xạ (DC thẳng đều vs 2 dây song hành triệt tiêu vs Dipole mở loe).
  - Phân biệt đúng vai trò cơ bản của $R_{rad}$, $R_L$, $X_A$.
  - Đổi đúng mốc vàng $-10\text{ dB}$ và làm đúng các phép tính cơ bản ở Câu 2 và Câu 3 (tính $R_{rad}$, $|\Gamma|$, $S_{11}$, $VSWR$, $e_r$, $e_{cd}$, $e_0$ và kiểm tra bảo toàn công suất).
  - Nhận diện đúng tính cảm/dung ở Câu 3(e) và Câu 4, nhắc được bẫy "cục điện trở 50 Ω" ở Câu 5(b).

### 4 Lỗi sai / Lỗ hổng tư duy Giáo viên trưởng đã bắt ra (-1.75 điểm)

| # | Vị trí & Điểm trừ | Lỗi sai / Lỗ hổng của Học sinh | Chuẩn tư duy Kỹ sư RF Viettel 20 triệu |
| :-: | :--- | :--- | :--- |
| **1** | **Câu 5(b)**<br>`-0.75đ` | Chỉ lặp lại lý thuyết "cục điện trở 50 Ω" mà **KHÔNG dùng thước đo bước sóng $\lambda_0$** để phản biện bằng số lượng vật lý. | Tại $2.4\text{ GHz}$: $\lambda_0 = c/f = 125\text{ mm}$. Anten mini $10\text{ mm} = 0.08\lambda_0 \ll \lambda_0/4$ ($31.25\text{ mm}$), tức **nhỏ điện ($ka < 1$)**. Theo **giới hạn Chu**, nhỏ điện *bắt buộc* băng thông hẹp; băng rộng tới $400/2400 = 16.7\%$ là bằng chứng vật lý tố cáo **tổn hao cực lớn** hoặc **cáp đồng trục VNA đang bức xạ thay anten**! |
| **2** | **Câu 5(a)**<br>`-0.50đ` | Mơ hồ ranh giới giữa **"mất 50% của phối hợp liên hợp"** và **"$e_r = 100\%$ trên đường truyền 50 Ω"**. | Phải chỉ rõ ranh giới mặt chuẩn: tổng công suất nguồn $P_s = |V_g|^2/(4R_g)$ mất 50% đốt nóng ngay trong nội trở $R_g$; phần thoát khỏi nguồn gọi là công suất khả dụng $P_0 = P_{av} = |V_g|^2/(8R_g) = \frac{1}{2}P_s$. Đứng ngoài cổng cáp nhìn vào anten thì $e_r = 100\%$ tính trên $P_0$ nên **KHÔNG hề mâu thuẫn** với 50% tính trên $P_s$! |
| **3** | **Câu 2(2)**<br>`-0.25đ` | Nói $R_{RF} \propto \sqrt{f}$ theo công thức nhưng **quên kiểm tra điều kiện áp dụng $b \gg \delta$**. | Phải tính/ước lượng $\delta$ của đồng ở **100 MHz ($\approx 6.61\ \mu\text{m}$)** và **10 GHz ($\approx 0.66\ \mu\text{m}$)** để chứng minh bán kính dây $b \gg \delta$ thỏa mãn trước khi kết luận $R_{RF}$ tăng đúng 10 lần! |
| **4** | **Câu 3(e) & Câu 4**<br>`-0.25đ` | Chọn đúng tụ/cuộn cảm bù phần ảo nhưng **chưa đánh giá hiệu quả sau bù** và thiếu con số $L$ cụ thể ở Câu 4. | Kỹ sư thật phải tính tiếp sau bù: ở Câu 3(e), $Z_{A,\text{mới}} = 45\ \Omega \implies |\Gamma| = 5/95 \approx 0.0526 \implies S_{11,\text{mới}} \approx -25.58\text{ dB}$ (cải thiện gần $14\text{ dB}$!). Ở Câu 4 ($Z_{in} = 54.9 - j38.8\ \Omega$ tại $2.41\text{ GHz}$), cần cuộn cảm nối tiếp $L = \dfrac{38.8}{2\pi \times 2.41\times 10^9} \approx \mathbf{2.56\text{ nH}}$. |

---

## 🛠️ CÁC HẠNG MỤC GIÁO TRÌNH & HÌNH ẢNH VỪA NÂNG CẤP CHO VÒNG 2

1. **Vẽ thêm ảnh gỡ rối mới (đã kiểm tra thị giác đạt chuẩn 100%):**
   - `images/fix01_go_roi_50pt_va_kich_thuoc_dien.png`:
     - *Nửa trái:* Sơ đồ trực quan tách bạch 2 vùng **Bên trong máy phát ($P_s$, mất 50% ở $R_g$)** vs **Bên ngoài cổng cáp ($P_0 = P_{av} = 100\%$ sóng tới đi vào anten)** qua ranh giới mặt chuẩn VNA.
     - *Nửa phải:* Thước đo bước sóng theo đúng tỷ lệ mm tại $2.4\text{ GHz}$ ($\lambda_0 = 125\text{ mm}$, $\lambda_0/2 = 62.5\text{ mm}$, $\lambda_0/4 = 31.25\text{ mm}$ vs mini $10\text{ mm} = 0.08\lambda_0$), khung cảnh báo **Giới hạn Chu** và 2 nghi phạm thực tế tại phòng Lab (tổn hao FR-4/đồng mảnh vs cáp VNA bức xạ hộ).
2. **Bổ sung trực tiếp vào cuối [Bai_01_GiaoTrinh.md](./Bai_01_GiaoTrinh.md):**
   - Mục **6. 🩹 Góc Gỡ Rối & Băm Nhỏ (Sửa 4 lỗi Vòng 1 chuẩn Viettel 20 triệu)**, nhúng ảnh `./images/fix01_go_roi_50pt_va_kich_thuoc_dien.png`.
   - Băm nhỏ từng bước 4 nút thắt: (1) ranh giới $P_s$ vs $P_0 = P_{av}$, (2) thước đo $\lambda_0$ + $ka$ + Chu limit, (3) bảng tra $\delta$ đồng từ 1 MHz → 10 GHz + khi nào dây siêu mảnh phá vỡ quy luật $\sqrt{f}$, (4) ví dụ tính kiểm chứng $S_{11,\text{mới}}$ và $P_{rad,\text{mới}}$ sau khi mắc linh kiện bù (tiếp nối Ví dụ 3).
   - Kèm **3 bài tập mồi dễ → khó** để học sinh tự khởi động trước khi vào Đề Vòng 2.
3. **Phát hành Đề kiểm tra nâng cấp Vòng 2:**
   - [Bai_01_DeKiemTra_Vong2.md](./Bai_01_DeKiemTra_Vong2.md) (4 câu, thang 10.0 điểm, **không có đáp án**, đổi toàn bộ số liệu: $5.8\text{ GHz}$, LoRa $915\text{ MHz}$ kích thước $8\times 8\text{ mm}$, dây đồng $b = 0.5\text{ mm}$ vs dây siêu mảnh $b = 2\ \mu\text{m}$).

---

## 🏆 CHI TIẾT VÒNG 2 (Điểm: 10.0 / 10.0 — PASS KHÔNG TÌ VẾT!)

### Tóm tắt bài làm chuẩn xác của Học sinh (Vòng 2)

| Câu | Điểm | Kết quả & Lập luận nổi bật của Học sinh | Nhận xét của Giáo viên trưởng |
| :-: | :---: | :--- | :--- |
| **Câu 1**<br>*(Ranh giới $P_s$ vs $P_0$)* | **2.5 / 2.5** | Khẳng định **không mâu thuẫn** vì 2 mặt chuẩn khác nhau; minh họa sắc nét bằng ví dụ $P_s = 200\text{ W} \to P_g = 100\text{ W}$ (nóng trong $R_g$) và $P_0 = P_{av} = 100\text{ W}$ thoát ra đầu cáp ($e_r = 100\%$ tính trên $P_0$). | **Cực sắc!** Đúng tư duy kỹ sư RF khi đối diện câu hỏi bẫy phỏng vấn. |
| **Câu 2**<br>*($5.8\text{ GHz}, 60 - j40\ \Omega$)* | **3.0 / 3.0** | • $R_{rad} = 50\ \Omega$, $\|\Gamma\| = 0.3523$, $S_{11} = -9.06\text{ dB}$, $VSWR = 2.09$.<br>• $e_r = 87.59\%$, $e_{cd} = 83.33\%$, $e_0 = 72.99\%$.<br>• $P_{ref} = 0.2482\text{ W}$, $P_L = 0.2920\text{ W}$, $P_{rad} = 1.4599\text{ W}$ (tổng $= 2.0000\text{ W}$).<br>• Chọn cuộn cảm nối tiếp $L = \mathbf{1.10\text{ nH}}$ → $S_{11,\text{mới}} = \mathbf{-20.83\text{ dB}}$ (sâu hơn $11.77\text{ dB}$), $P_{rad,\text{mới}} = \mathbf{1.6529\text{ W}}$ (+$0.1930\text{ W}$ sóng thật), giải thích đúng lý do $e_{cd}$ không đổi. | **Tính đúng 100%, không sai 1 chữ số!** Trình bày rõ trước và sau bù đúng chuẩn báo cáo kỹ sư. |
| **Câu 3**<br>*(LoRa $915\text{ MHz}, 8\times 8\text{ mm}$)* | **2.5 / 2.5** | Tính đúng $\lambda_0 = 327.9\text{ mm} \implies 8\text{ mm} = 0.0244\lambda_0$, $ka \approx 0.08\text{–}0.11 \ll 1$ (nhỏ điện cực đoan). Vạch trần nghịch lý băng thông $FBW = 150/915 = 16.4\%$ so với **giới hạn Chu**, chỉ rõ 2 nghi phạm phòng Lab (**tổn hao FR-4/đồng** và **cáp đồng trục VNA bức xạ hộ**) cùng cách đo xác minh (gain/efficiency buồng tối, gắn ferrite choke/balun). | **Phản biện xuất sắc!** Có đầy đủ số liệu bước sóng, quy luật vật lý và hành động đo kiểm thực tế. |
| **Câu 4**<br>*(Skin Depth & dây siêu mảnh)* | **2.0 / 2.0** | Tính chuẩn $\delta = 6.61\ \mu\text{m}$ @ $100\text{ MHz}$ và $0.66\ \mu\text{m}$ @ $10\text{ GHz}$. Kiểm tra $b = 0.5\text{ mm} \gg \delta$ nên chứng minh $R_{RF}$ tăng đúng **10 lần**. Giải thích chuẩn dây siêu mảnh $b = 2\ \mu\text{m}$: chưa vào chế độ hiệu ứng bề mặt hoàn toàn ở $100\text{ MHz}$ nên tỷ lệ tăng thực tế **nhỏ hơn 10 lần**. | **Tuyệt đối không tì vết!** Hiểu sâu điều kiện áp dụng thay vì học vẹt công thức. |

---

## 🧠 4 BÀI HỌC KHẮC CỐT ĐỂ ÔN LẠI TRONG 2 PHÚT (TRƯỚC KHI THI / PHỎNG VẤN)

1. **Ranh giới công suất không bao giờ lẫn:** $P_s = |V_g|^2/(4R_g)$ mất **50%** nóng trong $R_g$; phần ra được đầu cáp là $P_0 = P_{av} = |V_g|^2/(8R_g) = \frac{1}{2}P_s$. Đứng ngoài cổng cáp nhìn vào anten thì $e_r = 1 - |\Gamma|^2 = 100\%$ là tính trên **$P_0$**, không mâu thuẫn với 50% của $P_s$.
2. **Hễ thấy kích thước mm → lập tức đổi sang $\lambda_0 = c/f$:** Nhỏ hơn nhiều $\lambda_0/4$ ($ka < 1$) theo **giới hạn Chu** *bắt buộc* băng thông hẹp. Nếu băng rộng bất thường + $S_{11}$ sâu → nghi ngay **tổn hao lớn** (cục điện trở 50 Ω trá hình) hoặc **cáp VNA bức xạ hộ**!
3. **Luôn kiểm tra $b \gg \delta$ trước khi dùng $R_{RF} \propto \sqrt{f}$:** Thuộc nhanh 2 mốc của đồng: **$6.61\ \mu\text{m}$ @ 100 MHz** và **$0.66\ \mu\text{m}$ @ 10 GHz**. Nếu dây siêu mảnh ($b \lesssim \delta$ ở tần thấp) thì quy luật tăng $\sqrt{f}$ bị phá vỡ!
4. **Kỹ sư thật không dừng ở tính $L/C$:** Sau khi chọn linh kiện bù triệt tiêu phần ảo, bắt buộc tính tiếp **$S_{11,\text{mới}}$** (sâu thêm mấy dB?) và **$P_{rad,\text{mới}}$** (tăng thêm mấy W sóng thật?) — nhớ rõ linh kiện lý tưởng không tổn hao nên không làm đổi $e_{cd}$.

---

*✅ **Trạng thái phiên Bài 01:** ĐÃ ĐÓNG PHIÊN — **PASS 10.0 / 10.0**. Sẵn sàng mở khóa **Bài 02: Đồ thị bức xạ, Hệ số định hướng (Directivity), Tăng ích (Gain) & 3 Vùng trường**!*
