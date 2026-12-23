# ĐỀ KIỂM TRA BÀI 03: PHÂN CỰC, BĂNG THÔNG, KHẨU ĐỘ HIỆU DỤNG, FRIIS & RADAR

> **Thang điểm:** 10.0 điểm | **Thời gian gợi ý:** 60 phút
> **Quy định làm bài:**
> - **Tự làm 100%** (không mở giáo trình khi tính).
> - Ghi rõ **từng bước biến đổi, đơn vị, và quy ước chuẩn** (chú ý quy đổi m ↔ cm ↔ km, Hz ↔ GHz, W ↔ mW ↔ dBm).
> - Các bài tính toán bằng dB khuyến khích **tự kiểm chéo bằng cách tính tuyến tính (số lần)** để tránh sai sót đổi đơn vị.
> - *Lấy tốc độ ánh sáng $c = 3\times 10^8\text{ m/s}$ (trừ khi bạn ghi rõ dùng giá trị chính xác $2.998\times 10^8\text{ m/s}$).*

---

## Câu 1 (1.5 điểm) — Hiểu bản chất bằng hình ảnh đời thường
1. Hãy dùng hình ảnh đời thường (tự chọn ẩn dụ trực quan dễ hiểu) để giải thích sự khác nhau giữa **phân cực thẳng (LP)**, **phân cực tròn (CP)** và **phân cực elip (EP)**.
2. Nêu quy tắc xác định chiều quay **RHCP** và **LHCP** theo **chuẩn IEEE** (ghi rõ ta phải đặt anten ở chế độ nào và nhìn theo hướng nào).
3. Giải thích trực quan (và chứng minh ngắn gọn bằng biểu thức nếu cần): **tại sao một anten phân cực thẳng (LP) khi thu sóng phân cực tròn (CP) luôn bị mất đúng $3\text{ dB}$ ($PLF = 0.5$)** bất kể ta xoay anten thẳng theo góc nào?
4. Trong thực tế chế tạo anten, tiêu chuẩn **$AR_{\text{dB}} \le 3\text{ dB}$** có ý nghĩa gì?

---

## Câu 2 (2.0 điểm) — Hệ số tổn hao phân cực (PLF) & Băng thông hiệu dụng chung
Tính **hệ số tổn hao phân cực `PLF`** (ghi rõ **cả giá trị số thập phân lẫn giá trị theo đơn vị dB**) cho 3 trường hợp ghép nối Tx–Rx dưới đây (giả sử sóng truyền từ Tx → Rx theo hướng $+z$, hai anten quay mặt đối diện nhau):
- **(a)** Anten phát và anten thu đều là **phân cực thẳng (LP)**, trục phân cực lệch nhau một góc **$60^\circ$**.
- **(b)** Anten phát là **phân cực thẳng (LP)** theo trục $x$, anten thu là **phân cực tròn trái (LHCP)**.
- **(c)** Anten phát là **phân cực tròn phải (RHCP)**, anten thu là **phân cực tròn trái (LHCP)**.

Và giải bài toán băng thông tổng hợp:
- **(d)** Một anten mảng băng Ka (cảm hứng từ bài tập Slide ET3280 Ch.2 tr.48) sau khi mô phỏng cho kết quả:
  - Dải tần đạt tỷ số trục $AR \le 2.8\text{ dB}$: **$26.8\text{ GHz} \text{ – } 36.2\text{ GHz}$**.
  - Dải tần đạt độ lợi thực $G_{\text{realized}} \ge 15.5\text{ dBic}$: **$27.5\text{ GHz} \text{ – } 35.5\text{ GHz}$**.
  - Hãy xác định **dải tần làm việc hiệu dụng chung**, **băng thông tuyệt đối (GHz)**, **tần số trung tâm $f_0$ (GHz)** và **băng thông tương đối FBW (%)**.

---

## Câu 3 (2.5 điểm) — Khẩu độ hiệu dụng & Phương trình truyền sóng Friis (tổng quát)
Một tuyến thông tin vi ba không gian tự do (thỏa mãn điều kiện trường xa) hoạt động ở tần số **$f = 5.8\text{ GHz}$**, khoảng cách giữa hai trạm **$R = 10\text{ km}$**.
- Công suất máy phát: **$P_t = 1\text{ W}$** (**$30\text{ dBm}$**).
- Hai anten phát và thu giống hệt nhau, có độ định hướng **$D_t = D_r = 20\text{ dBi}$**, hiệu suất dẫn–điện môi **$e_{cdt} = e_{cdr} = 80\%$**, hệ số phản xạ đầu vào **$|S_{11t}| = |S_{11r}| = -10\text{ dB}$**.
- Hai anten đều phân cực thẳng nhưng khi lắp đặt thực tế trên cột bị xoay lệch nhau một góc **$30^\circ$**.

**Yêu cầu:**
- **(a)** Tính **bước sóng $\lambda$** (cm) và **khẩu độ hiệu dụng cực đại lý tưởng $A_{em}$** ($\text{cm}^2$) của mỗi anten.
- **(b)** Tính **suy hao đường truyền không gian tự do $FSPL$** (dB) và **công suất thu thực tế $P_r$** tại đầu ra máy thu (trình bày bằng **cả đơn vị dBm lẫn nW / µW**), sử dụng đầy đủ phương trình Friis tổng quát. **Bắt buộc trình bày đủ 2 cách để kiểm chéo:**
  - Cách 1: Tính theo dạng **cộng trừ dB** (thực chiến).
  - Cách 2: Tính theo dạng **tuyến tính / số lần** (hệ SI).

---

## Câu 4 (2.0 điểm) — Thực chiến Radar Viettel ($1/R^4$)
Một hệ thống **Radar Monostatic** (dùng chung 1 anten phát–thu, $R_1 = R_2 = R$) hoạt động ở băng X tại tần số **$f = 10\text{ GHz}$**:
- Công suất phát đỉnh: **$P_t = 10\text{ kW}$**.
- Độ lợi anten (đã bao gồm hiệu suất dẫn–điện môi, khớp trở kháng và phân cực hoàn hảo): **$G_t = G_r = 30\text{ dBi}$**.
- Mục tiêu là một chiếc UAV có tiết diện phản xạ radar (RCS) **$\sigma = 0.5\text{ m}^2$**, bay ở khoảng cách **$R = 20\text{ km}$**.

**Yêu cầu:**
- **(a)** Tính công suất tín hiệu phản xạ thu được **$P_r$** tại trạm Radar (trình bày bằng **W** và **dBm**).
- **(b)** Nếu yêu cầu thiết kế nâng cấp hệ thống để **tăng tầm phát hiện mục tiêu lên gấp đôi ($40\text{ km}$)** trong khi giữ nguyên độ nhạy thu tối thiểu $P_{r,\min}$, anten và loại mục tiêu UAV như cũ, thì **phải tăng công suất phát $P_t$ lên bao nhiêu lần** (tương ứng bao nhiêu **kW**)? Giải thích ngắn gọn vì sao.

---

## Câu 5 (2.0 điểm) — Câu hỏi phỏng vấn Kỹ sư RF/Anten Viettel (mốc 20 triệu)
Trong một buổi họp kỹ thuật, một kỹ sư phát biểu:
> *"Tần số càng cao thì sóng điện từ bay trong chân không càng bị không khí 'hút' mạnh hơn, nên suy hao đường truyền không gian tự do ($FSPL$) mới tăng theo $f^2$!"*

Bằng lập luận vật lý chặt chẽ — **bắt buộc sử dụng công thức khẩu độ hiệu dụng $A_{em} = \frac{\lambda^2}{4\pi} D_0$ và hình ảnh "cái lưới bắt sóng"** — hãy **bác bỏ nhận định sai trên**:
1. Chỉ rõ lỗi logic ngay trong câu nói (liên quan đến môi trường chân không tuyệt đối).
2. Chỉ rõ xem mật độ công suất sóng tới $W_i$ tại khoảng cách $R$ có phụ thuộc tần số $f$ hay không.
3. Giải thích **nguyên nhân thật sự** khiến $FSPL \propto f^2$ khi cố định độ lợi anten phát và thu ($G_t, G_r$). *(Có thể lấy thêm 1 phép so sánh tỷ lệ số cụ thể khi tăng $f$ lên $n$ lần để lập luận thuyết phục tuyệt đối.)*
