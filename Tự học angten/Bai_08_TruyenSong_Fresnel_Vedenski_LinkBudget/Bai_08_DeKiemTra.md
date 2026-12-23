# BÀI KIỂM TRA — BÀI 08: TRUYỀN SÓNG VÔ TUYẾN, MIỀN FRESNEL, VEDENSKI, ĐỐI LƯU, ĐIỆN LY & LINK BUDGET

- **Tổng điểm:** 10.0 điểm
- **Thời gian làm bài gợi ý:** 50–60 phút
- **Yêu cầu:** Tự làm 100%, không xem lại giáo trình khi tính toán. Trình bày rõ **công thức → đổi đơn vị → thay số → kết quả kèm đơn vị → kết luận**.

---

## Câu 1 (1.5 điểm) — Hiểu bản chất bằng hình ảnh

**(a) [0.75đ]** Hãy giải thích bằng hình ảnh (có thể dùng ví dụ đời thường hoặc vẽ phác sơ đồ) tại sao trong thông tin **sóng ngắn ($3\text{–}30\text{ MHz}$)** lại xuất hiện **Miền im lặng (Skip zone)** không thu được tín hiệu?

**(b) [0.75đ]** Hãy giải thích bằng hình ảnh tại sao **khúc xạ tầng đối lưu** lại làm cự ly tầm nhìn thẳng cực đại tăng thêm **15%** (từ hệ số $3.57$ lên $4.15$)? Đồng thời, hãy chỉ rõ **lỗi đánh máy** ở Slide ET3280 Ch.8 tr.19 về bán kính cong của tia sóng và viết lại giá trị đúng cùng cách kiểm chứng.

---

## Câu 2 (2.0 điểm) — Thiết kế cột vi ba vượt tòa nhà dùng Miền Fresnel

Một tuyến vi ba tầm nhìn thẳng (LOS) hoạt động ở tần số **$f = 6\text{ GHz}$**, dài tổng cộng **$10\text{ km}$**. Giữa tuyến có một tòa nhà chướng ngại vật cao **$h = 30\text{ m}$**, nằm cách trạm phát **$l_1 = 4\text{ km}$** và cách trạm thu **$l_2 = 6\text{ km}$**. Cột phát cao **$h_1 = 25\text{ m}$** (coi mặt đất phẳng).

**(a) [1.0đ]** Tính bán kính miền Fresnel thứ nhất **$F_1$ (m)** tại vị trí tòa nhà và khoảng hở tối thiểu **$\Delta h = 0.6\,F_1$ (m)** để đường truyền không bị che chắn.

**(b) [1.0đ]** Tính chiều cao tối thiểu của cột thu **$h_2$ (m)** để đường truyền thông thoáng hoàn toàn.

---

## Câu 3 (2.0 điểm) — Giao thoa 2 tia, Vedenski & Mặt đất cong có đối lưu

Một trạm phát vô tuyến ở tần số **$f = 300\text{ MHz}$** ($\lambda = 1\text{ m}$), công suất phát **$P = 1\text{ kW}$**, anten phát có hệ số tăng ích **$G = 4$** (lần), đặt trên cột cao **$h_1 = 36\text{ m}$**. Trạm thu đặt trên cột cao **$h_2 = 16\text{ m}$**, ở khoảng cách **$r = 15\text{ km}$**.

**(a) [1.0đ]** Tính cự ly tầm nhìn thẳng cực đại trên mặt đất cong khi **không có khúc xạ ($r_0$)** và khi **có khúc xạ tầng đối lưu ($r_0'$)** (đơn vị: km). Cho biết trạm thu ở $15\text{ km}$ có nằm trong tầm nhìn thẳng không?

**(b) [1.0đ]** Kiểm tra điều kiện áp dụng công thức Vedenski ($h_1 h_2 \le \dfrac{\lambda r}{18}$ — lưu ý đổi đơn vị $r$ cho chuẩn!) rồi tính cường độ điện trường hiệu dụng **$E_h$ (mV/m)** tại trạm thu (coi mặt đất phẳng cho bước tính Vedenski này).

---

## Câu 4 (2.5 điểm) — Link Budget hoàn chỉnh kiểu Viettel

Bạn được giao thiết kế tuyến truyền dẫn không dây cho UAV hoạt động ở tần số **$f = 2.4\text{ GHz}$**, cự ly **$R = 5\text{ km}$**, băng thông tín hiệu **$B = 10\text{ MHz}$**. Thông số hệ thống như sau:
- **Phía phát (trên UAV):** $P_{tx} = 23\text{ dBm}$, tổn hao cáp phát $L_{tx} = 1\text{ dB}$, tăng ích anten phát $G_{tx} = 3\text{ dBi}$.
- **Kênh truyền:** Tổn hao lệch phân cực & môi trường tổng cộng $L_{\text{khác}} = 3\text{ dB}$.
- **Phía thu (trạm mặt đất):** Tăng ích anten thu $G_{rx} = 15\text{ dBi}$, tổn hao cáp thu $L_{rx} = 2\text{ dB}$, hệ số tạp âm máy thu $NF = 6\text{ dB}$, tỷ số tín/tạp tối thiểu yêu cầu $SNR_{\min} = 12\text{ dB}$.

Hãy tính chi tiết từng bậc (ghi rõ công thức và đơn vị):

**(a) [0.4đ]** Công suất bức xạ đẳng hướng tương đương **$EIRP$ (dBm)**.

**(b) [0.5đ]** Suy hao không gian tự do **$FSPL$ (dB)**.

**(c) [0.5đ]** Công suất tín hiệu thu được tại đầu vào máy thu **$P_{rx}$ (dBm)**.

**(d) [0.6đ]** Sàn nhiễu nhiệt nền **$N$ (dBm)** (tại nhiệt độ chuẩn $290\text{ K}$) và độ nhạy tối thiểu máy thu **$MDS$ (dBm)**.

**(e) [0.5đ]** Biên dự trữ đường truyền **Link Margin $M$ (dB)**. Kết luận tuyến UAV này có đạt yêu cầu ổn định ($M \ge 10\text{ dB}$) hay không?

---

## Câu 5 (2.0 điểm) — Phỏng vấn Kỹ sư Viễn thông Viettel 20 triệu

**(a) [1.0đ]** Tại sao thông tin **vệ tinh** (băng C/Ku/Ka, $4\text{–}30\text{ GHz}$) xuyên thẳng qua tầng điện ly được, còn **sóng ngắn HF ($3\text{–}30\text{ MHz}$)** lại bị bật ngược lại mặt đất? Hãy dùng công thức
$$\sin\theta_{th} = \sqrt{1 - \frac{80.8\, N_e(\text{m}^{-3})}{f_{\text{Hz}}^2}}$$
để chứng minh định lượng.

**(b) [1.0đ]** Khi một tuyến vi ba **$18\text{ GHz}$** bị sụt tín hiệu mạnh lúc trời mưa giông (Pha-đinh & suy hao mưa), kỹ sư viễn thông có những biện pháp hệ thống nào để giữ kết nối không bị đứt? Hãy nêu và giải thích ngắn gọn **ít nhất 3 biện pháp thực tế**.

---
*Chúc bạn làm bài tự tin và chính xác!*
