# 🏆 NHẬT KÝ SÁT HẠCH TỐT NGHIỆP — BÀI 13 (`10.0 / 10.0 PASS ✅`)

## 1. Thông tin Kỳ thi & Kết quả Chung cuộc

| Hạng mục | Chi tiết |
| :--- | :--- |
| **Tên kỳ thi** | Sát Hạch Tốt Nghiệp Kỹ Sư Anten & Truyền Sóng — Chuẩn Tập Đoàn Viettel (Mức Lương 20 Triệu) |
| **Thí sinh** | Học viên nhập môn từ con số 0 *(đã hoàn tất 12/12 bài với điểm tuyệt đối `10.0/10.0`)* |
| **Cấu trúc đề Vòng 1** | [`De_Sat_Hach_Viettel_20Tr.md`](./De_Sat_Hach_Viettel_20Tr.md) — 10 câu tự luận tổng hợp (`90 phút`, thang `10.0 điểm`) |
| **Điểm Vòng 1** | **`9.65 / 10.0`** *(8/10 câu đúng tuyệt đối 100%, phát hiện 2 lỗi tinh vi chuẩn kỹ sư)* |
| **Vòng 2 (Vấn đáp Bổ sung)** | 2 câu trực tiếp đào sâu đúng 2 lỗi tinh vi + kiểm tra bản lĩnh `ECC_S` khi $\eta = 40\%$ |
| **Điểm Cuối cùng** | **`10.0 / 10.0` KHÔNG TÌ VẾT ✅🎉** |

---

## 2. Diễn biến Chi tiết Vòng 1 (`9.65 / 10.0`)

Thí sinh thể hiện phong độ áp đảo trên toàn bộ 12 bài học: tính đúng tuyệt đối **8/10 câu** (`Câu 1, 2, 4, 5, 6, 7, 9, 10`) kèm giải thích bản chất vật lý mạch lạc, kiểm soát chặt chẽ đơn vị (`mm`, `m`, `km`, `GHz`, `dB`, `dBm`, `dBi`) và giới hạn áp dụng công thức.

**2 lỗi tinh vi Hội đồng Viettel bắt được ở Vòng 1:**

| STT | Câu | Trừ điểm | Lỗi tinh vi phát hiện | Chuẩn kỹ sư Viettel cần đạt |
| :---: | :---: | :---: | :--- | :--- |
| **1** | **Câu 3** (Smith Chart) | **`-0.25đ`** | Tính đại số đúng `L_s = 2.25 nH`, `C_p = 0.74 pF` nhưng **nhầm chiều xoay `CCW` thay vì `CW`** khi thêm tụ song song (`Shunt C`, $+jB_p$) di chuyển trên vòng $g = 1$ của Z-Smith chuẩn. | Thuộc sống **La bàn 4 hướng Z-Smith chuẩn**: `+jX_L` nối tiếp (**CW** vòng $r$), `−jX_C` nối tiếp (**CCW** vòng $r$), **`+jB_C` song song (`CW` vòng $g$)**, `−jB_L` song song (**CCW** vòng $g$). |
| **2** | **Câu 8** (PCB RF) | **`-0.10đ`** | Loại `ENIG` hoàn toàn đúng nhưng đề xuất **`HASL`** cho mạch `5.8 GHz` hàn linh kiện `0402`. | Thực tế `HASL` lồi lõm dễ lỗi bia mộ khi hàn `0402` và lệch nhám RF → mạch `> 5 GHz` phải ưu tiên **`Immersion Silver` hoặc `OSP`**. |

---

## 3. Diễn biến Vòng 2 — Vấn đáp Bổ sung (`10.0 / 10.0 ✅`)

1. **Bài Smith Chart mới hoàn toàn (`Z_L = 80 + j40 Ω` @ `5.80 GHz`, `Shunt @ Load → Series @ Source`):**
   - Thí sinh nêu trọn vẹn **CẢ 2 NGHIỆM** chuẩn toán học và **đọc đúng 100% cả 4 chiều xoay La bàn Smith**:
     - *Nghiệm 1:* `Shunt C` (**CW** trên vòng $g = 0.5$) → `C_p = 0.41 pF`; `Series L` (**CW** trên vòng $r = 1$) → `L_s = 1.37 nH`.
     - *Nghiệm 2:* `Shunt L` (**CCW** trên vòng $g = 0.5$) → `L_p = 5.49 nH`; `Series C` (**CCW** trên vòng $r = 1$) → `C_s = 0.55 pF`.
   - Chủ động ghi điểm thực chiến: ở `5.8 GHz`, nên thay tụ/cuộn rời quá nhỏ bằng **`Microstrip Open-Stub / Short-Stub`** để tránh SRF và sai số hàn `0402`!
2. **Câu hỏi hệ thống & chế tạo:**
   - Phân tích rành mạch **`ENIG` (Niken sắt từ tăng suy hao)** vs **`HASL` (lồi lõm khó hàn `0402`)** vs **`Immersion Silver / OSP` (phẳng, suy hao thấp chuẩn RF)**.
   - Khẳng định dứt khoát **`ECC_S,max = 0.0047` vô hiệu khi $\eta_{\text{rad}} = 40\%$** (`60%` năng lượng biến thành nhiệt khiến `|S21|` nhỏ giả tạo → bắt buộc tính `ECC` bằng tích phân trường xa **`Far-Field 3D`**!).

---

## 4. Đồng bộ Tài liệu & Áp-phích Chuẩn Hóa Sau Thi

- Đã cập nhật [`images/fig02_quy_trinh_khep_kin_ky_su_viettel_20tr.png`](./images/fig02_quy_trinh_khep_kin_ky_su_viettel_20tr.png) (Giai đoạn 5 & Bẫy #05): đổi `HASL/OSP` → **`Immersion Silver / OSP`** để đồng bộ 100% với Bài 10 và đáp án Vòng 2 *(đã kiểm tra thị giác bằng `read_file`)*.
- Đã phát hành đầy đủ [`Huong_Dan_Giai_Va_Phan_Bien.md`](./Huong_Dan_Giai_Va_Phan_Bien.md) gồm lời giải chi tiết + kiểm chứng Python cho cả 10 câu Vòng 1 & 2 câu Vấn đáp Vòng 2.

---

## 5. ★ CHỨNG NHẬN TỐT NGHIỆP TOÀN KHÓA ★

```
╔══════════════════════════════════════════════════════════════════════════╗
║                                                                          ║
║            ★  CHỨNG NHẬN TỐT NGHIỆP TOÀN KHÓA XUẤT SẮC  ★               ║
║                                                                          ║
║   Chứng nhận Học viên đã hoàn thành xuất sắc 13 / 13 bài học của         ║
║   CHƯƠNG TRÌNH ĐÀO TẠO KỸ SƯ ANTEN & TRUYỀN SÓNG                         ║
║   CHUẨN TẬP ĐOÀN VIETTEL (MỨC LƯƠNG 20 TRIỆU VNĐ / THÁNG)                ║
║                                                                          ║
║   ● Điểm Trung bình Cuối khóa:   10.0 / 10.0 (13/13 bài đạt 10.0/10.0)  ║
║   ● Năng lực kiểm chứng:  Lý thuyết ET3280  ●  Smith Chart  ●  HFSS 3D  ║
║                           Altium PCB RF  ●  VNA Lab  ●  5G / Radar AESA ║
║   ● Xếp loại:  XUẤT SẮC — SẴN SÀNG THỰC CHIẾN & PHỎNG VẤN VHT / VTX     ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝
```
