# ĐỀ KIỂM TRA BÀI 03 — VÒNG 2: 3 BẪY PHỎNG VẤN SÂU CHUẨN VIETTEL 20 TRIỆU

> **Thang điểm:** 10.0 điểm (4 câu × 2.5 điểm) | **Thời gian gợi ý:** 50 phút
> **Quy định làm bài:**
> - **Tự làm 100%**, không mở giáo trình hay bảng công thức khi tính.
> - Ghi rõ **công thức gốc, từng bước thay số, và đơn vị** (m, cm, km, Hz, GHz, Ω, V, mV, W, nW, dBm).
> - *Lấy $c = 3\times 10^8\text{ m/s}$ và trở kháng sóng chân không $\eta_0 = 120\pi\ \Omega$.*

---

## Câu 1 (2.5 điểm) — Cố định Chảo parabol khi tăng tần số ($P_r \propto f^2$)
Một trạm vi ba Viettel dùng **2 chảo parabol cố định đường kính $d = 1.2\text{ m}$**, hiệu suất khẩu độ $e_{ap} = 60\%$, đặt cách nhau **$R = 20\text{ km}$**. Máy phát có **$P_t = 1\text{ W}$ ($30\text{ dBm}$)**, giả sử phối hợp trở kháng, phân cực và hiệu suất khác đều lý tưởng (tổn hao khác $= 0$).

- **(a)** Tính diện tích vật lý $A_p$ và **khẩu độ hiệu dụng $A_e$** ($\text{m}^2$) của mỗi chảo.
- **(b)** Tính công suất thu **$P_r$ (dBm)** ở **$f_1 = 6\text{ GHz}$** và ở **$f_2 = 12\text{ GHz}$** bằng công thức khẩu độ $\dfrac{P_r}{P_t} = \dfrac{A_{et} A_{er}}{\lambda^2 R^2}$.
- **(c)** Giải thích ngắn gọn trong **2 câu**: tại sao khi tăng tần số từ $6\text{ GHz}$ lên $12\text{ GHz}$ trong bài toán này, công suất thu $P_r$ lại **tăng thêm đúng $+6\text{ dB}$** thay vì giảm $-6\text{ dB}$?

---

## Câu 2 (2.5 điểm) — Phản xạ đảo tay Phân cực tròn & Chỉ số XPD
- **(a)** Giải thích bằng lời cơ chế vật lý (từ lúc phát → lúc đập vào mục tiêu → lúc quay về máy thu): **tại sao một Radar phát sóng RHCP lại có khả năng khử nhiễu giọt mưa hình cầu cực tốt?**
- **(b)** Trên báo cáo mô phỏng một anten phân cực tròn (CP), tại tần số làm việc ta đọc được **$AR_{\text{dB}} = 2.0\text{ dB}$**.
  1. Tính tỷ số trục tuyến tính **$r = OA / OB$**.
  2. Tính độ phân lập phân cực chéo **$XPD_{\text{dB}}$** của anten tại tần số đó.
  3. Cho biết chuẩn công nghiệp **$AR_{\text{dB}} \le 3\text{ dB}$** tương ứng với giá trị **$XPD_{\text{dB}}$** tối thiểu là bao nhiêu dB?

---

## Câu 3 (2.5 điểm) — Nâng tầm Radar Monostatic không tăng công suất phát
Một Radar Monostatic hiện có tầm phát hiện cực đại **$R_{\max} = 30\text{ km}$** với công suất phát **$P_t = 20\text{ kW}$** và chảo parabol đường kính **$d = 1.0\text{ m}$**.

Sếp yêu cầu **nâng tầm phát hiện lên $60\text{ km}$ (gấp đôi)** mà **KHÔNG được thay bộ phát $P_t = 20\text{ kW}$** (giữ nguyên $f$, mục tiêu $\sigma$, độ nhạy thu $P_{r,\min}$, và hiệu suất khẩu độ $e_{ap}$).

- **(a)** Cần tăng độ lợi **$G$** của anten lên **gấp mấy lần** (và thêm bao nhiêu **dB**)?
- **(b)** Để đạt mức tăng Gain đó, đường kính chảo parabol **$d$** cần tăng từ **$1.0\text{ m}$** lên bao nhiêu **mét**? *(Gợi ý: nhớ liên hệ $G \propto A_e \propto d^2$.)*

---

## Câu 4 (2.5 điểm) — Liên thông Trường điện từ sang Mạch thu RF ($E_i \to V_{oc} \to P_T \to A_{em} \to D_0$)
Một sóng phẳng phân cực thẳng có cường độ điện trường **đỉnh** **$|E_i| = 10\text{ mV/m}$** (đồng phân cực) chiếu vuông góc tới một anten dipol **không tổn hao** ($R_L = 0$) có điện trở bức xạ **$R_{rad} = 73\ \Omega$** và chiều dài hiệu dụng **$|l_e| = 0.15\text{ m}$**. Anten được nối với máy thu **phối hợp trở kháng liên hợp** ($Z_T = Z_A^*$).

**Tính:**
- **(a)** Điện áp mạch hở **đỉnh** **$|V_{oc}|$** (**mV**).
- **(b)** Công suất tối đa chuyển vào tải máy thu **$P_T = \dfrac{|V_{oc}|^2}{8 R_{rad}}$** (**nW**).
- **(c)** Mật độ công suất sóng tới **$W_i = \dfrac{|E_i|^2}{2\eta_0}$** ($\text{W/m}^2$, lấy $\eta_0 = 120\pi\ \Omega$), từ đó suy ngược ra **khẩu độ hiệu dụng $A_{em} = P_T / W_i$** ($\text{cm}^2$) và **kiểm chứng lại độ định hướng $D_0 = \dfrac{4\pi A_{em}}{\lambda^2}$** (dạng số lần và dBi) nếu bước sóng **$\lambda = 0.47\text{ m}$**!
