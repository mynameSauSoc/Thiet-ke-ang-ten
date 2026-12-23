# BÀI 09: LÀM CHỦ MÔ PHỎNG 3D EM ANSYS HFSS — BẢN CHẤT FEM, PORT, MESH, CẨM NANG BẮT BỆNH & TỰ ĐỘNG HÓA IRONPYTHON 2020 R1

> **Mục tiêu bài học:** Sau bài này, bạn sẽ đi từ việc *"bấm chạy HFSS theo cảm tính, ra đồ thị xấu không biết sửa biến nào"* đến việc **hiểu tận ruột FEM & Adaptive Meshing**, **đặt chuẩn Port/AirBox/Sweep không bao giờ tràn RAM 8 GB**, **nhìn `Jsurf` + Smith Chart bắt bệnh & chỉnh đúng thông số anten chỉ trong 1–2 vòng chạy**, và **tự động hóa dựng anten 3D bằng IronPython 2.7 gốc trên ANSYS HFSS 2020 R1** đúng chuẩn kỹ sư mô phỏng RF/Anten tại Viettel!
>
> **Nguồn kiến thức gốc:** Kinh nghiệm thực chiến **ANSYS HFSS 2020 R1 (`AnsysEM 20.1`)** trên laptop 8 GB RAM từ nhật ký tái lập bài báo **Liang et al. (IEEE AWPL 2015)** (`Liang_2015_DualBand_CP_Complementary_NOTE.md`), kết hợp quy trình chuẩn kiểm định mô phỏng RF/Anten trước khi xuất Gerber gia công.

---

## 🧭 Bản đồ nhanh Bài 09

1. **Bên trong HFSS thực sự chạy gì?** (FEM, Tứ diện, Adaptive Meshing & **3 Luật sắt + Bẫy RAM 8 GB**)
2. **Lumped Port vs Wave Port, Integration Line & De-embedding** (Lỗ hổng 80% sinh viên sai!)
3. **Cẩm nang "Bắt bệnh & Tùy chỉnh mọi thông số anten"** (Đọc `Jsurf` + Smith Chart + **6 Quy tắc Vàng**)
4. **Bản đồ nhạy tham số & Bảng thiết lập chuẩn HFSS cho 7 họ anten**
5. **Tự động hóa thực chiến:** Bộ công cụ `tools/rf_toolkit.py` & Script IronPython 2.7 `patch_ro4003_5p5GHz_hfss2020r1.py`
6. **3 Ca lâm sàng bắt bệnh mô phỏng có giải chi tiết từng bước** (từ thiết lập → chỉnh Patch → debug anten CP băng kép Liang 2015)
7. **Checklist 5 bước trước khi tin kết quả mô phỏng & xuất Gerber**

---

## PHẦN 1. BÊN TRONG HFSS THỰC SỰ CHẠY GÌ? (FEM, ADAPTIVE MESHING & LUẬT RAM 8 GB)

![Bên trong ANSYS HFSS: Lưới tứ diện FEM, AirBox và đồ thị hội tụ Adaptive Meshing](images/fig01_ben_trong_HFSS_FEM_Mesh_AirBox.png)

### 1.1. Hình dung đời thường (như dạy người chưa biết gì về điện)

Hãy tưởng tượng bạn muốn **vẽ bản đồ nhiệt** trong một căn phòng có đặt một bếp sưởi (anten):
- Máy tính không thể đo nhiệt độ tại **vô hạn** điểm trong không khí.
- Thay vào đó, **HFSS dùng phương pháp Phần tử hữu hạn (FEM — Finite Element Method):** nó cắt toàn bộ không gian 3D quanh anten thành **hàng chục nghìn khối kim tự tháp tam giác nhỏ** (gọi là **Tứ diện — Tetrahedra**), rồi giải phương trình Maxwell tại các đỉnh/cạnh của từng kim tự tháp đó!
- Chỗ nào nhiệt độ thay đổi điên cuồng (**sát bếp sưởi = khe hẹp, đường cấp nguồn có điện trường $\vec{E}$ mạnh**) → phải cắm **kim tự tháp siêu nhỏ** (lưới mịn).
- Chỗ nào thoáng đãng ngoài xa (**sát bức tường = biên `AirBox`**) → dùng **kim tự tháp to** (lưới thô) cho đỡ tốn bộ nhớ!

Đó chính là **Adaptive Meshing (Chia lưới tự thích nghi):**
- **Pass 1:** HFSS chia lưới sơ bộ, giải thử, xem chỗ nào điện trường còn "giật cục".
- **Pass 2:** HFSS tự chẻ nhỏ thêm ~25% các khối tứ diện ở đúng chỗ trường mạnh (`PercentRefinement = 25%`), rồi giải lại.
- **Pass 3, 4, 5…:** Cứ lặp đi lặp lại cho tới khi **kết quả $S_{11}$ giữa 2 vòng liên tiếp hầu như KHÔNG đổi nữa!** Lúc đó ta gọi là **HỘI TỤ (Convergence)**!

---

### 1.2. Bản chất vật lý & 4 Luật sắt thiết lập HFSS 2020 R1

#### Điều kiện hội tụ chuẩn:
$$\Delta S = \max_{i,j} \left| S_{ij}^{(k)} - S_{ij}^{(k-1)} \right| \le \text{MaxDeltaS}$$
- Trong đó $k$ là số thứ tự Adaptive Pass hiện tại.
- Ngưỡng chuẩn kỹ sư: **`MaxDeltaS = 0.02`** (hoặc `0.015` khi chốt đồ án/sản xuất, `0.025` khi chạy quét nhanh trên máy yếu).
- **Giới hạn áp dụng:** Nên đặt `MinimumConvergedPasses = 2` (phải đạt $\Delta S \le 0.02$ liên tiếp **ít nhất 2 vòng**) để loại trừ trường hợp một vòng may mắn trùng số giả!

#### 4 Luật sắt bắt buộc khi chạy HFSS 2020 R1:

1. **Luật 1 — Solution Frequency ($f_{\text{sol}}$) đặt ở TẦN SỐ CAO NHẤT:**
   - Lưới FEM được chia dựa theo bước sóng ở tần số $f_{\text{sol}}$ (mục tiêu mặc định $\approx \lambda_g / 3$).
   - Với **anten băng kép 2.4 & 5.8 GHz**, bước sóng tại 5.8 GHz **ngắn hơn 2.4 lần** so với 2.4 GHz!
   - $\implies$ **BẮT BUỘC đặt `f_sol = 5.8 GHz` (hoặc `6.0 GHz`)**. Nếu lỡ đặt `2.4 GHz`, lưới sẽ quá thô ở 5.8 GHz → sai lệch tần số & Gain băng cao hoàn toàn vô nghĩa!

2. **Luật 2 — Hộp bức xạ `AirBox` (`Radiation Boundary`) tính tại TẦN SỐ THẤP NHẤT ($f_{\min}$):**
   - Trong thế giới thật, sóng bay ra vô tận không quay lại. Trong HFSS, ta phải "nhốt" anten trong một hộp không khí `AirBox` giả lập không gian vô tận (`Radiation`).
   - Điều kiện vật lý để vách hộp hấp thụ sóng êm (không phản xạ giả đập ngược vào anten): khoảng đệm **`AirPad`** từ mép anten ra **mọi phía** phải thỏa mãn:
     $$\text{AirPad} \ge \frac{\lambda_0(f_{\min})}{4} = \frac{c}{4\, f_{\min}}$$
   - Ví dụ: Quét từ `2.0 GHz` đến `7.0 GHz` → $\lambda_0(2.0\text{ GHz}) = 150\text{ mm} \implies \text{AirPad} \ge 37.5\text{ mm}$ → chọn **`38 mm`**!
   - Với anten bức xạ **2 chiều** (Dipole, Monopole, ăng-ten bù Liang 2015), **bắt buộc đệm `AirPad` cả phía `-Z` lẫn `+Z`!**
   - **Phân biệt `Radiation` vs `PML` (Perfectly Matched Layer):**
     - `Radiation`: Nhẹ RAM, đủ chính xác khi sóng đập gần vuông góc vào vách hộp — dùng cho 90% anten thông thường.
     - `PML`: Giống lớp "mút hấp thụ sóng" đa lớp, tốn RAM hơn nhưng hấp thụ cực sạch ở mọi góc tới — **bắt buộc dùng khi đo anten Gain cao (Horn/Parabol) hoặc soi búp phụ cực nhỏ ($< -30\text{ dB}$)**!

3. **Luật 3 — Chọn đúng kiểu quét tần số (`Sweep Type`):**

   | Kiểu Sweep | Cơ chế | Lưu trường bức xạ (`SaveRadFields`)? | Dùng khi nào? |
   |---|---|:---:|---|
   | **`Interpolating`** | Giải thưa vài điểm rồi nội suy đường cong mịn | **Không** (mặc định) | **Cực nhanh!** Dùng vẽ đường cong **$S_{11}$ mịn (`0.01 GHz`)** |
   | **`Discrete`** | Giải thật đầy đủ Maxwell tại **từng điểm tần số** | **Có!** | **BẮT BUỘC** dùng khi vẽ đồ thị **`AR(f)`** và **`Gain(f)`** theo tần số! *(Mẹo băng kép: tách 2 dải Discrete nhỏ — `0.02 GHz` quanh băng thấp AR hẹp, `0.05 GHz` quanh băng cao!)* |
   | **`Fast`** | Ngoại suy hàm truyền từ điểm giữa | Không | Chỉ dùng cho **băng cực hẹp** ít biến thiên (dễ lỗi với anten cộng hưởng kép) |

4. **Luật 4 — Kinh nghiệm xương máu trên laptop 8 GB RAM (từ nhật ký thật Liang 2015):**

   > [!CAUTION]
   > **5 LỖI ĐÃ XẢY RA THẬT TRÊN `ANSYS HFSS 2020 R1` (Laptop 7.8 GB RAM usable):**
   > | Hiện tượng lỗi | Nguyên nhân thật | Cách sửa đã kiểm chứng |
   > |---|---|---|
   > | `Out of memory` ở Pass 2 (`216,406` tets!) | Ép lưới `MaxLength = 0.5 mm` lên **toàn bộ** mặt đồng & GND | Đổi lên **`1.2 – 1.5 mm`** (vd `1.4 mm`) → hội tụ mượt **`45,227` tets (`1.87 GB` RAM)**, sai số AR/IMBW `< 1%`! Muốn mịn khe hẹp thì chỉ vẽ 1 tấm dummy nhỏ phủ đúng khe! |
   > | `Error executing script in D:\Th?t k?...` | IronPython 2.7 của HFSS 2020 R1 **crash với đường dẫn có dấu tiếng Việt** | Chuyển toàn bộ `.py` và `.aedt` sang thư mục **thuần ASCII** (vd: `D:\HFSS_Sim\`)! |
   > | `Can not create property named 'R'` | Biến 1 ký tự (`R`, `h`, `c`, `e`) **trùng biến nội bộ HFSS** | Đổi sang tên tường minh $\ge 2$ ký tự: `R → R_semi`, `h → H_sub`! |
   > | `Length of port lines must be > 0` | `IntLine` trong `AssignLumpedPort` truyền tên biến thay vì số thực | Dùng tọa độ **số thực kèm đơn vị** (vd `"-0.765mm"`, `"0.8mm"`) và schema `["NAME:Modes", ...]`! |
   > | `ExportImageToFile` bị cắt ảnh khi chạy `-iconic` | Chạy thu nhỏ `-iconic` làm vỡ buffer ảnh | **Luôn xuất `.csv`** rồi vẽ đồ thị đối chiếu đẹp nét bằng Python (`matplotlib`)! |

---

## PHẦN 2. LUMPED PORT VS WAVE PORT, INTEGRATION LINE & DE-EMBEDDING

![So sánh Lumped Port vs Wave Port, Integration Line và De-embedding](images/fig02_LumpedPort_vs_WavePort_va_DeEmbed.png)

### 2.1. Hình dung đời thường (Lỗ hổng 80% sinh viên sai!)

Khi bơm sóng RF vào anten trên máy tính, bạn phải gắn một cái **"vòi bơm"** (`Port`). Có 2 loại vòi:
- **`Lumped Port` (Cái vòi cắm mini gắn bên trong nhà):** Bạn đặt một miếng chữ nhật đỏ bé xíu kẹp ngay giữa đường dây tín hiệu và mặt mass GND, nói thẳng với HFSS: *"Tớ chốt cứng cái vòi này $50\ \Omega$, cứ bơm vào đi!"*. Nhanh, tiện, nhưng nếu vòi đặt quá cao (đế PCB dày), bản thân cái vòi sinh ra **cảm kháng giả** làm lệch tần số!
- **`Wave Port` (Ống nối chuẩn công nghiệp gắn ngay tường ngoài `AirBox`):** HFSS tự chạy một bài toán phụ 2D trên chính mặt cắt ống nối để tính **chính xác hình dạng điện trường và trở kháng thực $Z_0(f)$** của đường vi dải/cáp đồng trục rồi mới bơm sóng êm ru vào anten!

### 2.2. Bảng so sánh & Công thức kích thước vàng của Wave Port

| Tiêu chí | **Lumped Port** | **Wave Port (Chuẩn công nghiệp)** |
|---|---|---|
| Vị trí đặt | **Bên trong** mô hình (kẹp giữa line & GND / 2 cánh dipole) | **Chạm mặt ngoài `AirBox`** (hoặc có **nắp PEC** chắn kín mặt sau!) |
| Độ chính xác $Z_0(f)$ | Khai báo cứng (`50 Ω` / `73 Ω`), không giải mode 2D | **Tự giải chính xác** trường 2D (Microstrip, CPWG, Coax, Waveguide) |
| Cảm kháng ký sinh | Có thể lớn khi đế $h$ dày hoặc kích thước tấm lệch | Gần như **bằng 0** (khi đúng kích thước vàng!) |
| Hợp dùng cho | Dipole, Monopole, IFA, ăng-ten nhỏ gọn | **Microstrip Patch, Coax Probe, Horn, Array 2×2, đo chuẩn PCB** |

#### Kích thước vàng cho Wave Port của đường vi dải (rộng $W$, đế dày $h$):
$$W_{\text{port}} \approx 6W \text{ – } 10W \qquad ; \qquad H_{\text{port}} \approx 5h \text{ – } 8h$$
- **Nếu vẽ Wave Port QUÁ NHỎ:** Hai mép bên bóp nghẹt trường điện rìa (fringing field) của đường vi dải $\implies$ sai $Z_0$, $S_{11}$ méo mó!
- **Nếu vẽ Wave Port QUÁ LỚN:** Mặt phẳng port biến thành một cái hộp cộng hưởng rỗng $\implies$ kích thích **mode bậc cao giả (waveguide box mode)** làm kết quả nhảy loạn ở tần số cao!

### 2.3. Hai "vũ khí bí mật": `Integration Line` & `De-embedding`

1. **`Integration Line` (Mũi tên định chiều pha):**
   - Là mũi tên nằm trên mặt Port, quy định chiều điện trường $\vec{E}$ chuẩn (thường vẽ **từ mặt mass GND đi thẳng lên đường tín hiệu**).
   - **Với 1 anten đơn lẻ:** Vẽ ngược thì chỉ đổi pha $S_{11}$? Không, $S_{11}$ là tỷ số phản xạ nên biên độ không đổi!
   - **NHƯNG với anten mảng 2 phần tử trở lên (2 cổng `P1`, `P2`):** Nếu cổng `P1` vẽ **GND → Line** mà cổng `P2` lỡ vẽ ngược **Line → GND** $\implies$ tín hiệu $S_{21}$ / pha kích thích bị **ĐẢO $180^\circ$**, hai phần tử ngược pha nhau **triệt tiêu búp chính, tách đôi giản đồ bức xạ!**

2. **`De-embedding` (Phép dịch mặt chuẩn pha trên Smith Chart):**
   - Giả sử anten Patch nối với mép bo (nơi đặt Wave Port) qua một đoạn đường vi dải $50\ \Omega$ dài $L_f = 15\text{ mm}$.
   - Khi chưa bật De-embedding, HFSS đo $Z_{in}$ tại **đầu cổng ($y = 0$)**. Sóng chạy thêm một vòng $2 L_f$ nên điểm trở kháng trên đồ thị Smith bị **quay tròn theo chiều kim đồng hồ một góc $2\beta L_f$** — biến điện trở thuần $115\ \Omega$ thành một số phức kỳ dị kiểu $30 - j45\ \Omega$, nhìn vào rất dễ sửa sai!
   - Khi bật **`DoDeembed = True`**, **`DeembedDist = L_f`** (đúng `15 mm`!), HFSS tự quay ngược pha một góc $-2\beta L_f$ về **sát chân Patch ($y = 15\text{ mm}$)** để bạn đọc đúng trở kháng thực $Z_{\text{patch}}$!
   - *(Đúng chuẩn thực tế cũng đã áp dụng trong script `patch_ro4003_5p5GHz_hfss2020r1.py`: đoạn cáp đồng trục dài `L_coax = 4.0 mm` dưới mặt đất được `DeembedDist = 4.0mm` để đưa mặt chuẩn lên đúng `z = 0`!)*

---

## PHẦN 3. CẨM NANG "BẮT BỆNH & TÙY CHỈNH MỌI THÔNG SỐ ANTEN"

![Cẩm nang bắt bệnh và tùy chỉnh mọi thông số anten trên HFSS](images/fig03_cam_nang_bat_benh_va_tuy_chinh_anten.png)

> **Bí mật của kỹ sư RF giỏi:** Họ **không bao giờ** chạy Optimize mù 500 lần chờ máy tính đoán mò! Họ mở **2 hình ảnh** là biết chính xác cần vặn đúng biến nào để đạt mục tiêu chỉ trong **1–2 vòng chạy!**

### 3.1. Quy trình 3 bước đọc ảnh trường (Hình dung đời thường)

1. **Bước 1 — Mở `Jsurf` (Mật độ dòng điện bề mặt) tại tần số cộng hưởng $f_{\text{sim}}$:**
   - Hãy tưởng tượng `Jsurf` giống **camera nhiệt soi xem chỗ nào trên anten đang "làm việc cật lực"**:
     - **Chỗ MÀU ĐỎ RỰC:** Nơi dòng điện chảy cuồn cuộn $\implies$ **quyết định trực tiếp tần số $f_0$** của băng đó!
     - **Chỗ MÀU XANH DƯƠNG:** Vùng "ngủ/chết" $\implies$ bạn có kéo dài hay cắt ngắn chỗ đó, $f_0$ cũng **gần như chẳng nhúc nhích!**
2. **Bước 2 — Mở `Smith Chart` tại đúng tần số $f_0$:**
   - Nếu đáy $S_{11}$ chưa xuống sâu $\le -10\text{ dB}$, đừng đoán mò! Nhìn xem dấu marker đang nằm ở **bên phải** ($R_{in} > 50\ \Omega$), **bên trái** ($R_{in} < 50\ \Omega$), **nửa trên** (thừa cảm kháng $+jX$), hay **nửa dưới** (thừa dung kháng $-jX$)!
3. **Bước 3 — Đối chiếu Bảng 6 Quy tắc Chỉnh sửa Mọi Thông số dưới đây rồi chạy `Parametric Sweep` nhỏ!**

### 3.2. Bảng 6 Quy tắc Vàng tùy chỉnh mọi loại anten

| # | Triệu chứng trên HFSS | Soi gì trước? | Kê đơn chỉnh sửa chuẩn xác | Công thức / Mẹo nhớ nhanh |
|:---:|---|---|---|---|
| **1** | **$f_0$ QUÁ CAO** (đáy $S_{11}$ lệch phải so với mục tiêu) | `Jsurf` tìm vùng **ĐỎ rực** | **Kéo DÀI đường đi dòng điện** (↑ $L$ patch / ↑ nhánh IFA / khoét khe bắt dòng chạy vòng vèo) hoặc tăng $\varepsilon_r$ | $L_{\text{mới}} \approx L_{\text{cũ}} \cdot \dfrac{f_{\text{sim}}}{f_{\text{mục tiêu}}}$ |
| **2** | **$f_0$ QUÁ THẤP** (đáy $S_{11}$ lệch trái) | `Jsurf` tìm vùng **ĐỎ rực** | **CẮT NGẮN đường đi dòng điện** (↓ $L$ / ↓ stub $W_1$ / ↓ nhánh IFA) hoặc giảm $\varepsilon_r$ | Cấm chỉnh vùng màu xanh dương! |
| **3** | **$S_{11}$ NÔNG ($> -10\text{ dB}$)** dù đúng $f_0$ | **Smith Chart** tại $f_0$ | • $R_{in} > 50\ \Omega$ → kéo feed **gần tâm** Patch (↑ Inset $y_0$, giảm $X_{\text{probe}}$) / tap IFA gần mass hơn<br>• $R_{in} < 50\ \Omega$ → kéo feed **ra mép** (↓ $y_0$, tăng $X_{\text{probe}}$)<br>• Lệch $+jX/-jX$ → bù tụ/cuộn nối tiếp hoặc chỉnh độ rộng khe ghép | Tại tâm Patch $R = 0$; tại mép $R \approx 240\text{–}300\ \Omega$:<br>$R(y_0) \approx R_{\text{edge}}\cos^2\!\left(\frac{\pi y_0}{L}\right)$ |
| **4** | **Băng thông hẹp (`IMBW` bé)** | Hệ số phẩm chất $Q$ & số mode cộng hưởng | **Giảm $Q$:** tăng độ dày đế $h$, giảm $\varepsilon_r$; hoặc **ghép cộng hưởng kép** (khe U-slot, mấu ký sinh sát $f_0$, khuyết GND) | Hai đáy $S_{11}$ ghép sát nhau có thể **nhân đôi băng thông**! |
| **5** | **Tỷ số trục $AR > 3\text{ dB}$** (trượt chuẩn CP) | Hoạt ảnh `Jsurf` pha $0^\circ \to 90^\circ \to 180^\circ \to 270^\circ$ | Nếu dòng chỉ lắc 1 chiều (LP) → thêm/tăng **mấu nhiễu loạn** (vát 2 góc chéo Patch, chỉnh $W_1, L_2$ ở Liang 2015) để sinh thành phần vuông góc **bằng biên độ, lệch pha $90^\circ$** | Luôn dùng `Discrete` bước nhỏ (`0.02 GHz`) ở băng AR hẹp! |
| **6** | **Gain thấp** (bức xạ yếu) | So sánh `Directivity`, `RealizedGain` & Pattern | ↓ tổn hao điện môi (đổi FR-4 $\tan\delta=0.02 \to$ RO4003C $\tan\delta=0.0027$), thêm **mặt phản xạ/AMC** chặn búp sau (**$+3\text{ dB}$**), hoặc **ghép mảng** (**$+3\text{ dB}$** mỗi lần nhân đôi phần tử!) | `RealizedGain` đã trừ cả mất mát phản xạ $S_{11}$! |

---

## PHẦN 4. BẢN ĐỒ NHẠY THAM SỐ & BẢNG CẤU HÌNH HFSS CHO 7 HỌ ANTEN

![Bản đồ nhạy tham số và bảng cấu hình HFSS chuẩn cho 7 họ anten](images/fig04_ban_do_nhay_tham_so_va_quy_trinh_7_ho.png)

> **Quy tắc tách biến cực hay (nhìn Hình 04A & 04B):**
> - **Biến `L` (chiều dài)** và **biến `y0` / `X_probe` (vị trí cấp nguồn)** hoạt động **gần như độc lập nhau!**
> - Vì vậy, **thứ tự tối ưu chuẩn** luôn là: **(1) Chỉnh `L` để đưa $f_0$ về đúng mục tiêu → (2) Chỉnh `y0` / `X_probe` để kéo đáy $S_{11}$ xuống sâu $-20\text{ dB}$ → (3) Kiểm tra lại $f_0$ lần cuối!**

### Kiểm chứng thực tế từ Parametric Sweep `Liang 2015` (trên HFSS 2020 R1 thật):
- **Tăng `W1`** (chiều dài khe chữ L): `12.00 → 13.00 → 13.85 → 14.50 mm` ⇒ **đáy `AR_Low` dịch xuống** `2.64 → 2.52 → 2.42 → 2.34 GHz` (đúng hệt Quy tắc 1: kéo dài đường dòng ⇒ hạ tần số!).
- **Tăng `L2`** (bề rộng mấu chữ nhật): `0.50 → 1.00 → 1.50 → 3.00 mm` ⇒ **đỉnh $S_{11}$ băng thấp dịch lên** `2.50 → 2.54 → 2.58 → 2.64 GHz` và `AR_Low` dịch `2.34 → 2.58 GHz`.
- **Tăng `Wf`** (bề rộng đường feed): `1.53 → 1.85 → 2.15 → 2.45 mm` ⇒ trở kháng đường feed đổi theo $\implies$ độ sâu $S_{11}$ thay đổi mạnh (`-13.28 → -10.58 → -9.42 dB`).
- **Tất cả 7 họ anten** (Dipole, Patch, IFA/PIFA, Yagi, Horn, Helical, Mảng 2×2) đều có cấu hình chuẩn Port / `AirBox` / biến chỉnh $f_0$ / biến chỉnh $Z_{in}$ trong **Bảng 04C** ở hình trên!

---

## PHẦN 5. TỰ ĐỘNG HÓA THỰC CHIẾN: `rf_toolkit.py` & IRONPYTHON 2.7 (`HFSS 2020 R1`)

### 5.1. Bộ công cụ tính nhanh Python: `tools/rf_toolkit.py`
Đã được viết sẵn và kiểm thử 0 lỗi tại: `D:\Thiết kế ăng ten\Tự học angten\tools\rf_toolkit.py`

Chạy nhanh trong terminal:
```powershell
python "D:\Thiết kế ăng ten\Tự học angten\tools\rf_toolkit.py"
```
Các hàm chính bạn có thể gọi cho mọi đồ án/phỏng vấn:
- `wavelength(freq_ghz, eps_r)` → tính $\lambda_0, \lambda_g$ [mm]
- `s11_metrics(s11_db=...)` → quy đổi $S_{11} \leftrightarrow |\Gamma|, \text{VSWR}, e_r\ (\%), \text{Mismatch Loss (dB)}$
- `microstrip_width(z0_ohm, eps_r, h_mm)` → tính $W_f$ chuẩn Hammerstad-Jensen
- `patch_design(freq_ghz, eps_r, h_mm, z0_ohm, rin_edge_ohm)` → thiết kế **Microstrip Patch 4 bước** + rãnh `y0` + vị trí `probe_from_center` + `Wf_50ohm`
- `helical_design(freq_ghz, turns, pitch_angle_deg)` → thiết kế anten xoắn ốc Axial Mode
- `link_budget(...)` & `fresnel_zone(...)` → kiểm chứng Bài 08 trong 1 giây!
- `l_match_network(r_load, x_load, z0_ohm, freq_ghz)` → tự động tính **2 nghiệm mạng phối hợp chữ L (nH / pF)** cho mọi điểm đọc từ Smith Chart!
- `hfss_setup_guide(f_min_ghz, f_max_ghz, wf_mm, h_sub_mm)` → trả ngay `f_sol`, `AirPad`, kích thước `Wave Port`!

### 5.2. Script IronPython 2.7 chuẩn `ANSYS HFSS 2020 R1`
File script: `Bai_09_MoPhongHFSS_ChinhSuaThongSo/scripts/patch_ro4003_5p5GHz_hfss2020r1.py`

Mô hình dựng tự động **100% tham số hóa** (đã kiểm tra AST sạch 0 ký tự non-ASCII, 0 f-string, 0 `pyaedt`, 0 biến 1 ký tự):
- **Anten:** Microstrip Patch **5.5 GHz** trên đế **Rogers RO4003C** (`Dk = 3.55, tanδ = 0.0027, H_sub = 0.813 mm`), kích thước khởi tạo từ `rf_toolkit.patch_design()`: **`W_patch = 18.07 mm`, `L_patch = 14.22 mm`, `X_probe = 2.10 mm`**.
- **Cổng tiếp điện chuẩn công nghiệp:** Cáp đồng trục $50\ \Omega$ PTFE (`R_inner = 0.45 mm, R_outer = 1.50 mm` $\implies Z_0 = 49.85\ \Omega$), **Wave Port** kèm nắp PEC chắn sau và **`DoDeembed = True`, `DeembedDist = 4.0mm`** đưa mặt chuẩn pha lên đúng mặt GND `z = 0`!
- **Thiết lập tối ưu RAM 8 GB:** `f_sol = 6.0 GHz`, `AirPad = 18 mm` ($\ge \lambda_0/4 = 16.7\text{ mm}$ @ `4.5 GHz`), `MaxLength = 1.5 mm` trên `Top_Patch`, `Sweep_S11` (`Interpolating 0.01 GHz`), `Sweep_FF` (`Discrete 0.05 GHz`).
- **Cách chạy an toàn:** Copy sang thư mục không dấu `D:\HFSS_Sim\patch_ro4003_5p5GHz_hfss2020r1.py` → mở HFSS 2020 R1 → `Tools > Run Script...` → giữ `RUN_SIMULATION = False` để bấm **`HFSS > Validation Check`** xanh 100% và xoay 3D kiểm tra trước khi bấm *Analyze All*!

---

## PHẦN 6. 3 CA LÂM SÀNG BẮT BỆNH MÔ PHỎNG (GIẢI CHI TIẾT TỪNG BƯỚC)

### Ca lâm sàng 1 (Siêu dễ — Tính thiết lập HFSS chuẩn cho anten băng kép 2.45 / 5.2 GHz)
**Đề bài:** Bạn cần mô phỏng anten Wi-Fi băng kép `2.45 GHz & 5.2 GHz`, dải quét từ **`1.9 GHz` đến `6.5 GHz`**. Đường vi dải $50\ \Omega$ rộng `W_f = 2.4 mm`, đế dày `h = 1.2 mm`. Hãy tính `f_sol`, `AirPad`, kích thước `Wave Port` và chọn loại Sweep!

**Giải từng bước:**
1. **`Solution Frequency` (`f_sol`):** Lấy tần số cao nhất của dải cần giải $\implies$ **`f_sol = 6.5 GHz`** (hoặc `5.5–6.0 GHz` tùy dải biên, ở đây chọn **`6.5 GHz`** để lưới mịn đều tới tận biên trên dải quét!).
2. **`AirPad` tối thiểu (tính ở `f_min = 1.9 GHz`):**
   $$\lambda_0(1.9\text{ GHz}) = \frac{299.792}{1.9} \approx 157.8\text{ mm} \implies \text{AirPad}_{\min} = \frac{157.8}{4} = 39.45\text{ mm}$$
   $\implies$ Chọn tròn **`AirPad = 40 mm`** ở mọi phía!
3. **Kích thước `Wave Port` (`W_f = 2.4 mm, h = 1.2 mm`):**
   - $W_{\text{port}} = 6W\text{–}10W = 14.4\text{ – }24.0\text{ mm}$ (khuyên chọn `18 mm`).
   - $H_{\text{port}} = 5h\text{–}8h = 6.0\text{ – }9.6\text{ mm}$ (khuyên chọn `7.5 mm`).
4. **Kiểu Sweep:** `Sweep_S11` chọn **`Interpolating`** (bước `0.01 GHz`); `Gain(f)/AR(f)` chọn **`Discrete`** (2 dải ngắn quanh `2.45 GHz` bước `0.02 GHz` và quanh `5.2 GHz` bước `0.05 GHz`).

---

### Ca lâm sàng 2 (Trung bình — Chẩn đoán & sửa Patch RO4003C 5.5 GHz chỉ trong 1 vòng)
**Đề bài:** Chạy thử Patch RO4003C mục tiêu **`f_target = 5.50 GHz`** (`W = 18.07 mm, L = 14.22 mm, X_probe = 2.10 mm`). Kết quả HFSS (đã hội tụ $\Delta S = 0.015$, đã De-embed) trả về:
- Đáy $S_{11}$ rơi ở **`f_sim = 5.78 GHz`**, độ sâu chỉ **`-8.1 dB`**.
- Marker trên Smith Chart tại `5.78 GHz` đọc được **`Z_in = 22 - j4 Ω`**.

**Bắt bệnh & Kê đơn:**
1. **Chẩn đoán tần số:** Đang cao hơn mục tiêu:
   $$\frac{5.78 - 5.50}{5.50} \times 100\% = +5.09\% \quad (\text{quá CAO!})$$
   Áp dụng **Quy tắc 1** (kéo dài đường dòng $\implies$ tăng `L_patch`):
   $$L_{\text{mới}} \approx 14.22 \times \frac{5.78}{5.50} = \mathbf{14.94\text{ mm}}$$
2. **Chẩn đoán phối hợp trở kháng:** Phần ảo `-j4 Ω` đã gần 0 (cộng hưởng tốt), nhưng phần thực **$R_{in} = 22\ \Omega < 50\ \Omega$** $\implies$ tỷ lệ phản xạ $|\Gamma| = \left|\frac{22 - j4 - 50}{22 - j4 + 50}\right| = 0.392 \implies |S_{11}| = -8.13\text{ dB}$ (tụt mất `15.4%` công suất phản xạ!).
   - Áp dụng **Quy tắc 3:** Vì $R_{in} < 50\ \Omega$ (đang đặt probe **quá gần tâm Patch**, nơi điện trở bằng `0`), ta cần **kéo `X_probe` RA PHÍA MÉP hơn** (tăng `X_probe` từ `2.10 mm` lên quét `2.8 – 3.5 mm`)!

---

### Ca lâm sàng 3 (Thực chiến / Phỏng vấn Viettel — Chỉnh anten CP băng kép Liang 2015 thật)
**Tình huống thật từ nhật ký mô phỏng (`Liang_2015_DualBand_CP_Complementary_NOTE.md`):**
Sau khi khắc phục lỗi đường dẫn tiếng Việt, đổi `R → R_semi`, hạ lưới từ `0.5 mm` xuống `1.4 mm` (`45,227` tets, `1.87 GB` RAM), kết quả thật thu được:
- **Băng 1:** `f0 = 2.577 GHz` (lệch `+3.08%` so với `2.50 GHz` bài gốc), `S11 = -13.28 dB` (`VSWR = 1.55`, hiệu suất phối hợp $e_r = 95.3\%$), `Zin @ 2.41 GHz = 54.9 - j38.8 Ω`, `AR_min = 1.73 dB @ 2.42 GHz` (RHCP, `ARBW = 59 MHz`).
- **Băng 2:** `f0 = 5.750 GHz` (lệch chỉ `-0.86%`!), `AR_min = 0.96 dB @ 5.335 GHz` (LHCP, `ARBW = 678 MHz`).

**Bài học rút ra cho kỹ sư RF:**
- Tại `2.41 GHz`, phần thực `54.9 Ω` đã sát `50 Ω`, nhưng có **phần dung kháng `-j38.8 Ω`** vì đang chưa cộng hưởng đúng tâm `2.41 GHz` (do `Wf = 1.53 mm` suy luận + dùng Lumped Port không có đầu SMA thật).
- **Nếu muốn kéo cả $S_{11}$ và $AR$ ở băng 1 trùng khít hơn `2.41 GHz`:** nhìn kết quả quét thật ở Phần 4 — tăng nhẹ `W1` (`13.85 → 14.1 mm`) giúp hạ cả $S_{11}$ lẫn $AR$ xuống tần thấp, sau đó tinh chỉnh nhẹ `L2` (`1.0 mm`) để giữ `AR_Low <= 3 dB`!
- **Nếu muốn nâng Gain & hiệu suất $\eta_{\text{rad}}$:** áp dụng **Quy tắc 6** — chuyển từ **FR-4** ($\tan\delta = 0.02, \eta_{\text{rad}} = 83.3\%$ ở B1) sang **Rogers RO4003C** ($\tan\delta = 0.0027$) ⇒ thực tế đã đo kiểm chứng trên HFSS (`RO_v3`) **nhảy vọt lên `95.25%` (`+11.97%`!)** và **`99.49%` ở B2!**

---

## PHẦN 7. CHECKLIST 5 BƯỚC TRƯỚC KHI TIN KẾT QUẢ MÔ PHỎNG & XUẤT GERBER

1. **`HFSS > Validation Check`** xanh 100% (không thiếu ranh giới, không overlap).
2. **Hội tụ (`Convergence`):** Kiểm tra `MaxDeltaS <= 0.02`, tối thiểu `2` pass liên tiếp đạt chuẩn, biểu đồ `Max ΔS` giảm đều (không nhảy giật).
3. **Năng lượng & bức xạ hợp lý:** Kiểm tra **hiệu suất bức xạ $\eta_{\text{rad}} \le 100\%$** (nếu $\eta_{\text{rad}} > 100\%$ $\implies$ lưới quá thô hoặc `AirBox` lỗi!).
4. **Kiểm tra độc lập lưới & `AirBox` (Mesh Sensitivity Test):** Nới rộng `AirPad` thêm `20%` hoặc giảm `MaxDeltaS` từ `0.02 → 0.01`, nếu $f_0$ đổi `< 1%` và $S_{11}$ giữ nguyên hình dạng → kết quả **ĐÁNG TIN CẬY** để xuất Gerber!
5. **Đủ dung sai thực tế:** Nhớ trừ hao sai số chế tạo ($\varepsilon_r$ FR-4 thực tế có thể lệch `4.2 – 4.7`, đầu nối SMA hàn thật kéo tần thấp nhẹ) trước khi khóa thiết kế.

---

> **Bước tiếp theo:** Hãy gấp tài liệu lại và tự làm **[Bai_09_DeKiemTra.md](Bai_09_DeKiemTra.md)** (thang 10 điểm — 5 câu thực chiến HFSS chuẩn kỹ sư RF Viettel)!

---

## 8. 🩹 Góc Gỡ Rối & 3 Bí Kíp Cao Thủ HFSS (Tính chuẩn $y_{0,\text{mới}}$, Symmetry giảm 75% RAM, Bẫy `Solve Inside` & `RealizedGain`)

> **Tại sao có mục này?** Ở bài kiểm tra Vòng 1 (đạt **8.50/10**), bạn đã rất vững kiến thức nền HFSS — nhưng để chạm **10/10 chuẩn kỹ sư mô phỏng EM tại Viettel**, ta cần vá kín **3 bí kíp nâng cao** giúp: **(1) đánh trúng $50\ \Omega$ ngay trong 1 phát tính**, **(2) cắt giảm 50–75% RAM mà không mất độ chính xác**, và **(3) tuyệt đối không bị lừa bởi số liệu ảo (`GainTotal` vs `RealizedGainTotal`)**!

![Gỡ rối Vòng 1 Bài 09: Symmetry giảm 75% RAM, Bẫy Solve Inside, RealizedGain và Tính chuẩn y0_mới](./images/fix09_tinh_y0_symmetry_PML_va_2D_3D_copper.png)

---

### 8.1. Bí kíp 1 — Tính trực tiếp `y0_mới` trong 1 phát chạy (Không đoán mò!) & 3 cách gán lớp đồng

#### (a) Quy trình 2 bước suy ngược $R_0 \to y_{0,\text{mới}}$:
Ở mô hình đường truyền của Microstrip Patch, điện trở tại độ sâu rãnh inset $y_0$ tuân theo hàm $\cos^2$:
$$R_{\text{in}}(y_0) = R_0 \cos^2\!\left(\frac{\pi y_0}{L}\right)$$
*(với $R_0$ là điện trở tại mép bức xạ $y_0 = 0$; **BẮT BUỘC đặt máy tính ở chế độ `RADIAN`** khi bấm $\cos$ và $\arccos$!)*

- **Bước 1 — Suy ngược $R_0$ từ mô phỏng cũ $(L, y_0, R_{\text{in}})$:**
  $$R_0 = \frac{R_{\text{in}}(y_0)}{\cos^2(\pi y_0 / L)}$$
- **Bước 2 — Tính $y_{0,\text{mới}}$ trên chiều dài $L_{\text{mới}}$ để đánh trúng $Z_0 = 50\ \Omega$:**
  $$y_{0,\text{mới}} = \frac{L_{\text{mới}}}{\pi}\,\arccos\!\left(\sqrt{\frac{50}{R_0}}\right)$$

**Ví dụ minh họa từng bước (số liệu mẫu Patch 5.5 GHz RO4003C):**
Giả sử mô phỏng cũ có $L = 14.22\text{ mm}$, $y_0 = 3.50\text{ mm}$ cho $f_{\text{sim}} = 5.78\text{ GHz}$ và $R_{\text{in}} = 108\ \Omega$:
1. Kéo dài Patch về mục tiêu $5.50\text{ GHz}$: $L_{\text{mới}} = 14.22 \times \frac{5.78}{5.50} = \mathbf{14.94\text{ mm}}$.
2. Suy ngược $R_0$: $\frac{\pi \times 3.50}{14.22} = 0.7732\text{ rad} \implies \cos(0.7732) = 0.7157 \implies \cos^2 = 0.5122 \implies R_0 = \frac{108}{0.5122} = \mathbf{210.9\ \Omega}$.
3. Tính $y_{0,\text{mới}}$: $\sqrt{50 / 210.9} = 0.4869 \implies \arccos(0.4869) = 1.0622\text{ rad} \implies y_{0,\text{mới}} = \frac{14.94}{\pi} \times 1.0622 = \mathbf{5.05\text{ mm}}$!

*(Kiểm chứng nhanh bằng Python: `math.acos(math.sqrt(50/210.9)) * 14.94 / math.pi = 5.05 mm` — chính xác tuyệt đối!)*

#### (b) 3 cách mô hình hóa lớp đồng `35 µm` & Bẫy `Solve Inside`:

| Cách mô hình | Thiết lập trên HFSS | Độ chính xác | Tải RAM | Khi nào dùng? |
|---|---|:---:|:---:|---|
| **1. Tấm 2D `Perfect E`** | Tấm 2D (`0 µm`) gán `PerfectE` | Bỏ qua tổn hao đồng $R_c$ (Gain hơi lạc quan $+0.2\text{–}0.6\text{ dB}$) | Siêu nhẹ | Chạy nháp kiểm tra hình học/tần số |
| **2. Tấm 2D `Finite Conductivity`** | Tấm 2D gán **`Copper` (`35 µm` + Surface Roughness)** | **★ Chuẩn vàng ★** — tính đủ tổn hao đồng & độ nhám! | Siêu nhẹ | **95% bài toán thực tế & báo cáo đồ án/công ty!** |
| **3. Khối đồng 3D dày `35 µm`** | Khối 3D thật, **BẮT BUỘC BỎ TÍCH `Solve Inside`** | Rất cao (bắt được hiệu ứng khe dày) | Nhẹ nếu **TẮT** `Solve Inside`! | Chỉ khi khe/vi dải cực hẹp cần xét độ dày cạnh đồng |

> [!CAUTION]
> **VÌ SAO BẬT `Solve Inside` TRÊN ĐỒNG 3D Ở TẦN GHz LÀ "TỰ SÁT RAM"?**
> Ở tần số cao, dòng điện chỉ chạy sát mặt ngoài lá đồng trong lớp mỏng gọi là **độ sâu da (Skin Depth)**:
> $$\delta = \sqrt{\frac{1}{\pi f \mu_0 \sigma_{\text{Cu}}}}$$
> Với đồng ($\sigma = 5.8 \times 10^7\text{ S/m}$): ở **$2.4\text{ GHz}$**, $\delta = \mathbf{1.35\ \mu\text{m}}$; ở **$5.8\text{ GHz}$**, $\delta = \mathbf{0.87\ \mu\text{m}}$ — **nhỏ hơn độ dày đồng $35\ \mu\text{m}$ tới 40 lần!** Nếu tích `Solve Inside`, HFSS phải chia lưới dày đặc **bên trong** lá đồng cực mỏng đó, làm số tứ diện nổ vọt hàng trăm nghìn và treo máy ngay!

---

### 8.2. Bí kíp 2 — Tuyệt chiêu `Symmetry Plane` giảm 50–75% RAM & Khi nào dùng `PML`

#### (a) Quy tắc vàng phân biệt `Perfect E` vs `Perfect H`:
- Hãy tưởng tượng một tấm gương phản chiếu đặt qua mặt phẳng đối xứng của anten:
  - **Mặt cắt `Perfect H` (Tường từ — đặt SONG SONG với vectơ $\vec{E}$):** Giữ **NGUYÊN chiều** điện trường $\vec{E}$ ở hai bên mặt cắt!
  - **Mặt cắt `Perfect E` (Tường điện — đặt VUÔNG GÓC với vectơ $\vec{E}$):** Điện trường $\vec{E}$ phải **đứng vuông góc** với mặt cắt (mũi tên đi vào/đi ra, đổi dấu hai bên!).
- **Lợi ích khổng lồ trên laptop 8 GB RAM:**
  - Cắt **1 mặt phẳng** → thể tích giải còn **1/2** → **giảm ~50% RAM** (chạy nhanh ~2×)!
  - Cắt **2 mặt phẳng vuông góc** (vd Patch hoặc Dipole đối xứng hoàn toàn) → thể tích còn **1/4** → **giảm ~75% RAM** (chạy nhanh ~4×)!
- **Lưu ý sống còn `Impedance Multiplier`:** Nếu mặt cắt Symmetry **chẻ đôi ngay qua giữa cổng kích thích (Port)**, nhớ vào thiết lập cổng chỉnh:
  - `Perfect H` chẻ đôi cổng → **`Impedance Multiplier = 2`** (tính trên 1 nửa dòng $I/2$ nên $Z_{\text{full}} = 2 Z_{\text{half}}$).
  - `Perfect E` chẻ đôi cổng → **`Impedance Multiplier = 0.5`** (tính trên 1 nửa điện áp $V/2$ nên $Z_{\text{full}} = 0.5 Z_{\text{half}}$).

#### (b) Khi nào bắt buộc dùng `PML` thay `Radiation Boundary`?
- **`Radiation Boundary (ABC)`:** Đệm $\ge \lambda_0/4$ ở $f_{\min}$, nhẹ RAM, đủ chuẩn cho 90% anten thông thường.
- **`PML` (Perfectly Matched Layer — Lớp hấp thụ hoàn hảo):** Bắt buộc dùng trong các tình huống khắt khe:
  1. Đo **búp phụ cực sâu** ($< -25\text{ dB}$ đến $-40\text{ dB}$), độ phân lập phân cực chéo (XPD) cao hoặc anten Radar/Horn.
  2. **Mảng pha quét góc rộng ($> 45^\circ$)** (nơi sóng đập xiên vào vách hộp — `Radiation` dễ sinh phản xạ giả!).
  3. Muốn **kéo gọn `AirBox`** xuống chỉ còn $\approx \lambda_0/8$ để giảm số tứ diện ở tần số thấp!

---

### 8.3. Bí kíp 3 — Bẫy đọc nhầm `GainTotal` vs `RealizedGainTotal` & `Driven Modal` vs `Driven Terminal`

#### (a) Đừng để `GainTotal` đánh lừa bạn!
- **`GainTotal`** $= e_{cd} \cdot D_0$ (**CHƯA trừ suy hao phản xạ $e_r = 1 - |\Gamma|^2$!**).
  - Ví dụ số: Một anten có $D = 6.5\text{ dBi}$, $e_{cd} = 85\%$ nhưng phối hợp tệ **$S_{11} = -3.0\text{ dB}$** ($|\Gamma|^2 = 0.501 \implies e_r = 49.9\%$, mất $3.02\text{ dB}$!).
  - HFSS vẫn hiển thị **`GainTotal = 5.79 dBi`** (nhìn tưởng ngon!).
  - Nhưng thực tế **`RealizedGainTotal = 2.77 dBi`** (hụt đúng **$3.02\text{ dB}$** — mất một nửa công suất phát!).
- **Luật sắt:** Khi so sánh với **kết quả đo phòng câm** hoặc đưa vào bảng **Link Budget**, **BẮT BUỘC đọc `RealizedGainTotal`** (hoặc `RealizedGainRHCP/LHCP` với anten CP)!

#### (b) Phân biệt nhanh `Driven Modal` vs `Driven Terminal`:

| Chế độ giải | Bản chất | Ưu tiên dùng khi nào? |
|---|---|---|
| **`Driven Modal`** | Tính ma trận $S$ dựa trên **mode trường điện từ** (công suất sóng tới/phản xạ) | Ống dẫn sóng (Waveguide), Anten Loa (Horn), bài toán 1 cổng cổ điển |
| **`Driven Terminal`** | Tính ma trận $S$ dựa trên **điện áp & dòng điện đầu cực (node/pin)** | Chuẩn công nghiệp hiện đại cho **PCB vi dải, cặp đường vi sai (differential), IC/SMA connector, mảng nhiều cổng** |

> **Bài tập mồi tự kiểm tra trước khi thi Vòng 2:**
> 1. Với Patch cũ $L = 20\text{ mm}, y_0 = 6.0\text{ mm}$ đo được $R_{\text{in}} = 95\ \Omega$, hãy dùng chế độ **RADIAN** tính thử $R_0$! *(Gợi ý kiểm tra: $\cos^2(\pi \cdot 6 / 20) = \cos^2(0.3\pi) \approx 0.3455$).*
> 2. Tự hỏi: Khi chuyển từ `GainTotal` sang `RealizedGainTotal`, nếu anten phối hợp hoàn hảo $S_{11} = -25\text{ dB}$ ($|\Gamma|^2 = 0.003$) thì hai giá trị đó chênh nhau bao nhiêu dB?
>
> **Bước tiếp theo:** Hãy làm ngay **[Bai_09_DeKiemTra_Vong2.md](Bai_09_DeKiemTra_Vong2.md)** (4 câu nâng cao — thang 10.0 điểm chuẩn kỹ sư mô phỏng EM Viettel)!

