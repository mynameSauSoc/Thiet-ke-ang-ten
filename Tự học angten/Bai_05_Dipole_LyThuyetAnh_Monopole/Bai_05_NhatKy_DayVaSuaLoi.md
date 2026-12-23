# NHẬT KÝ DẠY & SỬA LỖI — BÀI 05: DIPOLE, LÝ THUYẾT ẢNH (PEC/PMC) & MONOPOLE

> **Thư mục bài học:** `D:\Thiết kế ăng ten\Tự học angten\Bai_05_Dipole_LyThuyetAnh_Monopole\`  
> **Chuẩn đầu ra:** Kỹ sư RF/Anten chuẩn Tập đoàn Viettel (10/10 không tì vết)

---

## 1. Tổng hợp kết quả đánh giá Vòng 1

| Hạng mục | Kết quả Vòng 1 | Trạng thái |
| :--- | :---: | :---: |
| **Điểm số Vòng 1 (`Bai_05_DeKiemTra.md`)** | **8.50 / 10.0** | **CHƯA PASS** (cần sửa lỗi thực chiến lên 10/10) |
| **Điểm mạnh của học sinh** | Giải đúng 100% các phép tính sách giáo khoa (dipole ngắn, monopole $\lambda/4$, phối hợp trở kháng $S_{11}$, lý thuyết ảnh cơ bản). | Đạt nền tảng lý thuyết |
| **Vấn đề cốt lõi** | Thiếu phản xạ thực chiến phòng Lab VNA, kỹ năng giải chính xác góc búp/NULL bằng lượng giác và các kỹ thuật nâng cao của Dipole (AMC/EBG, băng rộng, Folded Dipole). | Đã bổ sung & gỡ rối |

---

## 2. Chi tiết 3 lỗ hổng thực chiến phát hiện ở Vòng 1

| STT | Lỗ hổng & điểm trừ | Bản chất hiểu nhầm / thiếu sót | Hành động khắc phục của TA |
| :---: | :--- | :--- | :--- |
| **1** | **Bẫy đo VNA với Monopole trên PCB nhỏ** (*−0.50đ*, Câu 5b) | Học sinh kết luận *"Monopole không bắt buộc cần Balun"* mà thiếu điều kiện **mặt đất PEC phải rất rộng ($> \lambda$)**. Trên bo PCB nhỏ (cạnh mass $< \lambda/4$), dòng RF vẫn rò ngược ra vỏ ngoài cáp đồng trục đo VNA biến dây đo thành nửa dưới Dipole → làm sai lệch $S_{11}$ và đồ thị. | Bổ sung mục **8.1** trong `Bai_05_GiaoTrinh.md` + Panel **B** trong `fix05_giai_goc_bup_AMC_va_FoldedDipole.png`, hướng dẫn rõ 2 giải pháp phần cứng tại Lab: **Ferrite Bead** và **Sleeve Balun (ống Bazooka $\lambda/4$)**. |
| **2** | **Chưa biết giải chính xác góc búp $\theta_{\max}$ & góc mù $\theta_{\text{null}}$** (*−0.50đ*, Câu 4c) | Ở $h = \lambda$, học sinh chỉ nói được số búp và NULL tại $0^\circ$, nhưng chưa biết giải phương trình lượng giác $|2\sin(kh\cos\theta)|$ (ngang) hoặc $|2\cos(kh\cos\theta)|$ (đứng) để tìm ra chính xác từng độ. | Bổ sung mục **8.2** (băm nhỏ 3 bước giải) + **2 ví dụ mẫu kiểm chứng bằng Python** ($h=1.0\lambda$ ngang và $h=0.75\lambda$ đứng) + Panel **A** minh họa góc chính xác (`41.4°`, `75.5°`, `0°`, `60°`) & bảng công thức 2 dòng trong `fix05`. |
| **3** | **Thiếu 3 vũ khí kỹ sư thực chiến cho Dipole** (*−0.50đ*) | Chưa biết: (i) dùng **bề mặt giả từ AMC/EBG** (pha $0^\circ$ giả lập PMC) để gắn Dipole ngang sát kim loại ($h \approx 0.05\lambda$); (ii) **mở rộng băng thông Dipole** (giảm $L/d$, Biconical/Bow-tie); (iii) **Folded Dipole** ($R_{in} \approx 4 \times 73 \approx 292\text{–}300\ \Omega$) dùng cho Yagi-Uda. | Bổ sung mục **8.3** trong `Bai_05_GiaoTrinh.md` + ví dụ so sánh độ dày PEC vs AMC ở $2.4\text{ GHz}$ + Panel **C1/C2** trực quan trong `fix05`. |

---

## 3. Danh mục tài liệu nâng cấp sau Vòng 1 (sẵn sàng kiểm tra Vòng 2)

1. **Hình ảnh gỡ rối mới (đã kiểm tra thị giác bằng `read_file`, DPI 170, không chồng chữ/cắt mép):**
   - `images\fix05_giai_goc_bup_AMC_va_FoldedDipole.png`
2. **Giáo trình đã cập nhật:**
   - `Bai_05_GiaoTrinh.md` — Bổ sung mục **## 8. 🩹 Góc Gỡ Rối & Nâng Tầm Thực Chiến Lab/Viettel** (kèm 2 ví dụ mẫu Python-verified, tách biệt số liệu với đề Vòng 2).
3. **Đề kiểm tra Vòng 2 (KHÔNG đáp án, thang 10.0 điểm, 4 câu mới):**
   - `Bai_05_DeKiemTra_Vong2.md`
     - Câu 1 (2.5đ): Giải chính xác $\theta_{\max}, \theta_{\text{null}}$ cho Dipole ngang trên PEC tại $h = 0.75\lambda$.
     - Câu 2 (2.5đ): Giải $|AF_{\text{đứng}}|$ và tìm góc NULL cho Dipole đứng trên PEC tại $h = 0.5\lambda$.
     - Câu 3 (2.5đ): Bẫy đo VNA Monopole $2.4\text{ GHz}$ trên PCB $20\times 15\text{ mm}$ + chứng minh $R_{in,\text{folded}} \approx 4R_{rad}$.
     - Câu 4 (2.5đ): Bài toán phỏng vấn Viettel — Dipole ngang $5\text{ GHz}$ gắn sát UAV ($\le 5\text{ mm}$) bằng AMC/EBG.

---

## 4. Kết quả Vòng 2 — PASS tuyệt đối!
- **Điểm Vòng 2 (`Bai_05_DeKiemTra_Vong2.md`):** **10.0 / 10.0 ✅ (KHÔNG TÌ VẾT)**
  - **Câu 1 (2.5 / 2.5):** Dipole ngang trên PEC tại `h = 0.75λ`: $|AF(0^\circ)| = 2$ (cực đại); giải đúng toàn bộ $\theta_{\max} = 0.0^\circ,\ 70.5^\circ$ và $\theta_{\text{null}} = 48.2^\circ,\ 90.0^\circ$.
  - **Câu 2 (2.5 / 2.5):** Dipole đứng trên PEC tại `h = 0.5λ`: $|AF(90^\circ)| = |AF(0^\circ)| = 2$; giải đúng góc NULL duy nhất trong $(0^\circ, 90^\circ)$ là $\theta_{\text{null}} = 60.0^\circ$.
  - **Câu 3 (2.5 / 2.5):** Chẩn đoán chuẩn hiện tượng **dòng RF rò ngược ra vỏ ngoài cáp đồng trục VNA** trên PCB nhỏ `20×15 mm < λ/4` biến dây đo thành nửa dưới Dipole + nêu đủ 2 giải pháp phần cứng tại Lab (**Ferrite Bead** & **Sleeve Balun / ống Bazooka $\lambda/4$**); chứng minh chuẩn $R_{in,\text{folded}} = 4R_{rad} \approx 292\text{–}300\ \Omega$ bằng bảo toàn công suất $P_{rad} = \frac{1}{2}I^2 R_{rad}$.
  - **Câu 4 (2.5 / 2.5):** Phỏng vấn Viettel ở `5 GHz`: tính chuẩn $h_{\text{PEC}} = \lambda/4 = 15\text{ mm} > 5\text{ mm}$ (không đạt); đề xuất **bề mặt giả từ AMC/EBG** (pha phản xạ $0^\circ$ thay vì $180^\circ$) giúp gắn sát siêu mỏng $\approx 0.05\lambda = 3\text{ mm} \le 5\text{ mm}$!
- **Trạng thái Bài 05:** **✅ HOÀN THÀNH (10.0 / 10.0)** — Sẵn sàng sang Bài 06 (Anten Mảng & Quét búp sóng)!

---

## 5. Bốn bài học khắc cốt ghi tâm sau Bài 05
1. **Phân bố dòng sóng đứng quyết định tất cả:** $L = \lambda/2$ (bụng ở giữa, $Z_{in} = 73 + j42.5\ \Omega$, cắt còn $0.47\text{–}0.48\lambda$ để $X_{in}=0$); $L = \lambda$ (nút dòng giữa $R_{in} \to \infty$); $L > 1.25\lambda$ (đảo chiều dòng làm chẽ búp — 6 cánh ở $1.5\lambda$).
2. **Không bao giờ quên điều kiện "Mặt đất vô hạn" của Monopole:** trên PCB nhỏ (`< λ/4`), **bắt buộc dùng Ferrite Bead hoặc Sleeve Balun $\lambda/4$** trên cáp VNA để chặn dòng rò vỏ cáp.
3. **Giải góc búp/NULL trên PEC chỉ có 2 công thức lượng giác:** Ngang $\to |2\sin(kh\cos\theta)|$, Đứng $\to |2\cos(kh\cos\theta)|$ (chỉ nhận $0 \le \cos\theta \le 1$).
4. **Ba tuyệt chiêu kỹ sư thực chiến cho Dipole:** **AMC/EBG** (pha $0^\circ$, siêu mỏng $0.05\lambda$), **giảm tỉ số $L/d$** (mở rộng băng thông 40–100%), và **Folded Dipole** ($4\times R_{rad} \approx 292\text{–}300\ \Omega$, cứu tinh của anten Yagi-Uda!).
