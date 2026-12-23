# 📝 ĐỀ KIỂM TRA VÒNG 2 — BÀI 01 (SÁT HẠCH CHUẨN KỸ SƯ VIETTEL 20 TRIỆU)

> **Thời gian gợi ý:** 45–60 phút  
> **Thang điểm:** 10.0 điểm (yêu cầu đạt **10/10 không tì vết** để mở khóa Bài 02)  
> **Quy định:** Đề Vòng 2 đổi toàn bộ số liệu và xoáy sâu vào 4 lỗ hổng tư duy của Vòng 1. **Tuyệt đối không kèm đáp án hay gợi ý lộ kết quả.** Trình bày chặt chẽ từng bước, kiểm tra điều kiện áp dụng công thức, ghi rõ đơn vị ($\Omega$, dB, W, mm, $\mu$m, nH/pF, %) và giải thích bản chất vật lý cho từng kết luận.

---

### Câu 1 (2.5 điểm — Phỏng vấn bẫy: Ranh giới công suất)
Một trưởng nhóm phỏng vấn hỏi bạn:
> *"Trong sách giáo khoa ghi: phối hợp liên hợp ($Z_A = Z_g^*$) dù hoàn hảo và không tổn hao vẫn **bị mất 50%** công suất trong nội trở $R_g$ của máy phát. Thế nhưng khi phối hợp đường truyền $50\ \Omega$ ($\Gamma = 0$), công thức lại bảo hiệu suất phản xạ **$e_r = 1 - |\Gamma|^2 = 100\%$**! Hai công thức này có mâu thuẫn với nhau không?"*

Hãy trả lời đầy đủ chuẩn kỹ sư:
1. Kết luận rõ **có mâu thuẫn hay không** và giải thích bằng **vị trí ranh giới đo (mặt chuẩn)**.
2. Mô tả bằng lời sơ đồ ranh giới giữa **$P_s$** (tổng công suất nguồn sinh ra), **$P_g$** (phần đốt nóng trong $R_g$), và **$P_0 = P_{av}$** (công suất sóng tới khả dụng trên đường truyền). Viết công thức của $P_s$, $P_{av}$ theo $|V_g|$ và $R_g$.
3. Dùng một ví dụ bằng số tự chọn (ví dụ công suất nguồn sinh ra là một số chẵn W) để chứng minh rõ hai con số 50% và 100% cùng đúng đồng thời.

---

### Câu 2 (3.0 điểm — Tính toán tổng hợp & Đánh giá hiệu quả sau bù)
Một anten hoạt động tại tần số **$f = 5.8\text{ GHz}$** có trở kháng vào:
$$Z_A = 60 - j40\ \Omega$$
Anten được nối với đường truyền chuẩn **$Z_0 = 50\ \Omega$**, biết điện trở tổn hao của anten là **$R_L = 10\ \Omega$** và công suất sóng tới khả dụng từ máy phát là **$P_0 = 2\text{ W}$**.

Hãy trình bày chi tiết từng bước:
- **(a)** Tính điện trở bức xạ $R_{rad}$, độ lớn hệ số phản xạ $|\Gamma|$, hệ số $S_{11}$ (dB), Return Loss $RL$ (dB), tỷ số sóng dừng $VSWR$, và chuỗi hiệu suất ($e_r$, $e_{cd}$, $e_0$). Sau đó tách chính xác 3 thành phần công suất $P_{ref}$, $P_L$, $P_{rad}$ (đơn vị W) và kiểm tra bảo toàn $P_{ref} + P_L + P_{rad} = 2\text{ W}$.
- **(b)** Muốn mắc **1 linh kiện lý tưởng nối tiếp** ngay tại đầu vào anten để triệt tiêu hoàn toàn phần ảo $-j40\ \Omega$ tại $5.8\text{ GHz}$, bạn chọn **tụ điện** hay **cuộn cảm**? Tính giá trị linh kiện (ghi rõ đơn vị **pF** hoặc **nH**).
- **(c)** Sau khi mắc linh kiện lý tưởng ở câu (b), hãy tính lại: trở kháng vào mới $Z_{A,\text{mới}}$, $|\Gamma_{\text{mới}}|$, **$S_{11,\text{mới}}$ (dB)** (cho biết sâu hơn trước bao nhiêu dB), $e_{r,\text{mới}}$, $e_{0,\text{mới}}$, và **$P_{rad,\text{mới}}$ (W)** (cho biết tăng thêm bao nhiêu W sóng bức xạ so với trước khi bù). Giải thích ngắn gọn tại sao $e_{cd}$ không đổi.

---

### Câu 3 (2.5 điểm — Phản biện thực chiến bằng Thước đo bước sóng $\lambda_0$)
Một đồng nghiệp thiết kế anten PCB kích thước **$8 \times 8\text{ mm}$** cho thiết bị **LoRa ở $f = 915\text{ MHz}$**, đem kết quả đo trên máy VNA khoe:
- $|S_{11}| = -18\text{ dB}$
- Băng thông $-10\text{ dB}$ rộng tới **$150\text{ MHz}$** (hãy tự tính $FBW = \Delta f / f_0$ theo %)

Hãy đóng vai Trưởng nhóm RF Viettel để phản biện:
1. Dùng **thước đo bước sóng chân không $\lambda_0 = c/f$** (lấy $c = 3 \times 10^8\ \text{m/s}$) để quy đổi kích thước anten $8\text{ mm}$ ra $\lambda_0$, so sánh với $\lambda_0/4$ và $\lambda_0/2$, đồng thời ước lượng $ka$ để kết luận anten thuộc loại gì.
2. Dựa vào **quy luật vật lý giới hạn Chu (*Chu Limit*)**, giải thích tại sao băng thông đo được là một "còi báo động đỏ".
3. Nêu ít nhất **2 nghi vấn vật lý thực tế** tại phòng Lab có thể gây ra hiện tượng đó, và chỉ rõ **cách đo/kiểm chứng cụ thể** để lật tẩy từng nghi vấn.

---

### Câu 4 (2.0 điểm — Hiệu ứng bề mặt Skin Depth & Điều kiện áp dụng)
Xét một dây dẫn bằng đồng có độ dẫn điện $\sigma = 5.8 \times 10^7\ \text{S/m}$, độ từ thẩm $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$.
1. Với thanh dây đồng có bán kính **$b = 0.5\text{ mm}$**:
   - Tính trực tiếp độ sâu thâm nhập $\delta$ (đơn vị $\mu\text{m}$) tại **$f_1 = 100\text{ MHz}$** và tại **$f_2 = 10\text{ GHz}$**.
   - Kiểm tra điều kiện áp dụng **$b \gg \delta$** ở cả hai tần số, rồi chứng minh từ công thức $R_{RF} = \dfrac{L}{2\pi b \sigma \delta}$ tại sao $R_{RF}$ tăng đúng **10 lần**.
2. **Câu hỏi vặn xoáy:** Nếu thay thanh dây trên bằng một sợi dây đồng siêu mảnh có bán kính **$b = 2\ \mu\text{m}$**, quy luật "$R_{RF}$ tăng đúng 10 lần khi tần số tăng từ $100\text{ MHz}$ lên $10\text{ GHz}$" có còn đúng nữa không? Giải thích rõ bằng hình ảnh mặt cắt dòng điện bên trong sợi dây ở hai tần số này (tỷ lệ tăng thực tế sẽ lớn hơn hay nhỏ hơn 10 lần?).

---

> **Tổng điểm: 2.5 + 3.0 + 2.5 + 2.0 = 10.0 điểm.**  
> *Ghi chú trước khi nộp:* Hãy tự rà lại **4 lỗi chí mạng từng mất điểm ở Vòng 1** (ranh giới $P_s$/$P_0$, thước đo $\lambda_0$ + Chu limit, điều kiện $b \gg \delta$, và đánh giá lại $S_{11,\text{mới}}$ + $P_{rad,\text{mới}}$ sau bù!).
