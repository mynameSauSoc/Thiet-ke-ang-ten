# BÀI KIỂM TRA VÒNG 1 — BÀI 11
## Chế tạo thật, Đo VNA Lab (SOLT), Sửa lệch Sim vs Meas bằng kit 0402 & Ứng dụng Đời sống thật

- **Thời gian làm bài gợi ý:** 45 – 60 phút
- **Tổng điểm:** **10.0 điểm**
- **Hình thức:** Tự luận + tính toán kỹ thuật (ghi rõ công thức, đơn vị và các bước trung gian; tự lực hoàn thành 100%, không mở giáo trình khi làm bài).
- **Hằng số sử dụng:** $c_0 = 2.99792458 \times 10^8\ \text{m/s}$, $Z_0 = 50\ \Omega$.

---

### Câu 1 (2.5 điểm) — Hiệu chuẩn SOLT & Port Extension trên mạch cao tần
1. **(1.0 điểm)** Giải thích ngắn gọn bằng bản chất vật lý:
   - Hiệu chuẩn **SOLT** làm nhiệm vụ gì, gồm 4 chuẩn nào, và sau khi hiệu chuẩn xong ta cần đo kiểm lại chuẩn nào để xác nhận đường đo đạt chất lượng tốt (nêu rõ ngưỡng $S_{11}$ tham chiếu)?
   - Vì sao đã hiệu chuẩn SOLT xong ở đầu cáp SMA rồi mà khi đo mạch PCB có mạng phối hợp $\Pi$ (`0402`) ta vẫn bắt buộc phải dùng **Port Extension** (hoặc *Electrical Delay*)? Nếu chừa hở mạch trước chân mạng $\Pi$ trên VNA thì ta nhận biết chỉnh đúng giá trị `ps` bằng cách quan sát dấu hiệu nào trên đồ thị Smith?
2. **(1.5 điểm)** Trên một bo PCB ăng-ten FPV hoạt động tại **$f_0 = 5.80\ \text{GHz}$**, đoạn đường truyền Microstrip `50 Ω` từ đầu nối SMA cạnh mạch tới chân đầu tiên của mạng phối hợp $\Pi$ có chiều dài vật lý **$\ell = 12.5\ \text{mm}$** và hằng số điện môi hiệu dụng **$\varepsilon_{reff} = 3.25$**. Hãy tính:
   - Bước sóng dẫn sóng $\lambda_g$ (`mm`) và tỷ số $\ell / \lambda_g$.
   - Thời gian trễ một chiều $\Delta t$ (`ps`) cần nhập vào máy VNA.
   - Góc xoay pha 1 chiều $\theta$ (`độ`) và góc xoay pha 2 chiều $\Delta\phi_{S_{11}}$ (`độ`, quy về cả góc trong khoảng $[0^\circ, 360^\circ)$).

---

### Câu 2 (3.0 điểm) — Phối hợp trở kháng thực chiến trên Smith Chart bằng kit 0402
Một ăng-ten Wi-Fi / IoT hoạt động tại **$f_0 = 2.45\ \text{GHz}$** sau khi lắp kín vào hộp nhựa bảo vệ được đo lại trên VNA (**đã hiệu chuẩn SOLT và bật Port Extension tới sát chân mạng $\Pi$**). Tại `2.45 GHz`, máy đọc được trở kháng:
$$Z_{\text{ant}} = 20 + j28\ \Omega$$

1. **(1.0 điểm)** Tính biên độ hệ số phản xạ $|\Gamma|$, giá trị $S_{11}$ (`dB`), tỷ số sóng đứng `VSWR`, phần trăm công suất bị phản xạ ngược và phần trăm công suất được truyền qua tải.
2. **(1.25 điểm)** Thiết kế **mạch phối hợp chữ L gồm 2 linh kiện** theo cấu trúc **`phần tử nối tiếp sát ăng-ten → phần tử song song sát nguồn 50 Ω`** để đưa $Z_{\text{ant}}$ về đúng $50\ \Omega$ tại `2.45 GHz`:
   - Nêu rõ mỗi bước di chuyển đi trên đường tròn nào của đồ thị Smith (đẳng điện trở hay đẳng điện dẫn, chiều kim đồng hồ hay ngược chiều kim đồng hồ).
   - Tính chính xác giá trị lý thuyết (`nH` hoặc `pF`) của **từng linh kiện** (nếu bài toán có 2 nghiệm thì trình bày đầy đủ cả 2 nghiệm và chọn 1 nghiệm để hoàn thiện).
   - Chọn cặp giá trị thương mại chuẩn **`E24`** gần nhất và **tính kiểm tra ngược** trở kháng đầu vào $Z_{\text{in}}$ cùng $S_{11}$ (`dB`) sau khi thay bằng linh kiện chuẩn `E24`.
3. **(0.75 điểm)** Khi đặt mua kit linh kiện dán **`0402`** để hàn vào mạng phối hợp trên ở `2.45 GHz`, bạn bắt buộc phải yêu cầu **chủng loại điện môi nào cho tụ điện**, **thông số `Q` / `SRF` tối thiểu nào cho cuộn cảm**, và cần tránh tuyệt đối những loại linh kiện nào?

---

### Câu 3 (2.5 điểm) — Chẩn đoán 4 tình huống sự cố đo VNA thực tế ở phòng Lab
Với **mỗi tình huống** dưới đây, hãy nêu rõ **(i) nguyên nhân vật lý cốt lõi**, **(ii) dấu hiệu đặc trưng trên màn hình VNA** và **(iii) cách khắc phục đúng kỹ thuật**:
1. **(0.625 điểm)** Khi đo một ăng-ten IFA có mặt đất nhỏ, tay không chạm vào bo ăng-ten nhưng chỉ cần **khẽ chạm vào vỏ sợi cáp đồng trục đo** là đường $S_{11}$ nhảy loạn xạ.
2. **(0.625 điểm)** Đặt trực tiếp bo mạch ăng-ten lên **mặt bàn thép** trong phòng Lab để đo nhanh thì đường cong $S_{11}$ bị gợn sóng lăn tăn và búp sóng biến dạng mạnh.
3. **(0.625 điểm)** Sinh viên tự hàn đầu nối SMA cạnh mạch nhưng để lại **một cục thiếc rất to, tròn** bao quanh chân tín hiệu trung tâm, khiến hõm $S_{11}$ nông hơn hẳn so với mô phỏng HFSS.
4. **(0.625 điểm)** Bo ăng-ten đo trần ngoài không khí đạt cộng hưởng đúng `2.44 GHz`, nhưng vừa **đóng vào vỏ hộp nhựa ABS** thì tần số cộng hưởng tụt xuống còn khoảng `2.30 GHz`.

---

### Câu 4 (2.0 điểm) — Thiết kế bài đo kiểm chứng đời sống thật & An toàn phòng Lab
Bạn muốn mang một **ăng-ten định hướng tự chế băng `5.80 GHz`** (có kích thước lớn nhất **$D = 14\ \text{cm}$**) ra sân trường để kiểm chứng thực tế cùng bộ **FPV (`5.80 GHz`)** mà không có buồng đo không phản xạ.
1. **(0.6 điểm)** Tính bước sóng $\lambda_0$ và **khoảng cách trường xa tối thiểu $R_{\min}$** cần bố trí giữa Tx và Rx (áp dụng đầy đủ tiêu chí an toàn trường xa cho cả ăng-ten nhỏ lẫn lớn). Đề xuất khoảng cách đo thực tế hợp lý ngoài sân.
2. **(0.5 điểm)** Mô tả gọn quy trình bố trí **đo búp sóng gần đúng** (độ cao đặt ăng-ten, loại chân đế, bước góc xoay trên bàn xoay, đại lượng đọc ở đầu thu và cách tính độ lợi tương đối so với ăng-ten zin).
3. **(0.5 điểm)** Khi vẽ đồ thị mức tín hiệu thu được (`RSSI` hoặc công suất thu theo `dBm`) theo khoảng cách từ `2 m` đến `40 m`, tại sao các điểm đo thực tế lại **nhấp nhô lên – xuống thành đỉnh và hõm** quanh đường thẳng lý thuyết **Friis**?
4. **(0.4 điểm)** Liệt kê **4 quy tắc an toàn sống còn** bắt buộc tuân thủ (tối thiểu 3 quy tắc cho máy **VNA phòng Lab** và 1 quy tắc riêng cho bộ phát **VTX FPV `5.8 GHz`**).

---
*Chúc bạn làm bài thật tập trung và đạt phong độ kỹ sư RF Viettel!*
