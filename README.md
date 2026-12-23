# Antenna Design & RF Simulation Portfolio

Repository tổng hợp các đồ án thiết kế, mô phỏng điện từ toàn sóng (**ANSYS HFSS 2020 R1**), bài báo khoa học định dạng **IEEE** và tài liệu tự học chuyên ngành **Anten & Siêu cao tần**.

---

## Cấu trúc thư mục

| Thư mục / Tệp | Nội dung chính |
|---|---|
| `DuAn_Mabaso2018_TaiDung_BaiBaoGoc/` | **Tái dựng mô phỏng HFSS 2020 R1** bài báo *Mabaso & Kumar (IJMOT, 2018)* — cấu hình **V11**, gồm file nguồn `.py` (IronPython 2.7), dự án `.aedt`, dữ liệu `.csv`, đồ thị 300 DPI và báo cáo kỹ thuật tái dựng. |
| `DuAn_Mabaso2018_CaiTien_Va_BaiBao/` | **Bản cải tiến phủ kín 100% Bluetooth (2.4 GHz) & WLAN (5.8 GHz)** — gồm mô phỏng HFSS `.aedt`/`.py`/`.csv` (kèm *Design Evolution*, *Parametric Study*, dung sai `εr` & đối chứng *Rogers RO4003C*), **Báo cáo đồ án chuẩn HUST** (`BaoCao_DoAn/`), **20 câu hỏi phản biện**, và **Bài báo khoa học chuẩn IEEE 2 cột** (`BaiBao_KhoaHoc_IEEE/`). |
| `A_Dual-Band_CP_Complementary_Antenna_Polished_TWP.docx` | Bản thảo tiếng Anh biên tập theo chuẩn TWP cho bài báo *Liang et al. (IEEE AWPL, 2015)*. |
| `DO_AN_TOT_NGHIEP_ANG_TEN_CP_BANG_KEP_HUST.docx` | Báo cáo đồ án tốt nghiệp ăng-ten bù phân cực tròn băng kép (chuẩn HUST). |
| `sim/`, `docs/`, `notes/` | Script HFSS `Liang2015_DualBand_CP_Complementary_HFSS2020R1.py`, báo cáo Markdown/builder, ghi chú phân tích 2 chiều và sổ tay lý thuyết anten. |
| `Tự học angten/` | Bộ giáo trình tự học **13 bài** về anten & RF (giáo trình, đề kiểm tra, hình minh họa, `tools/rf_toolkit.py`). |
| `Slides/` | Slide bài giảng và tài liệu tham khảo môn Anten và Truyền sóng. |

---

## Điểm nhấn kết quả (Mabaso 2018 — Bản cải tiến)

- **Phần mềm:** ANSYS HFSS 2020 R1 (DrivenModal, Wave Port đồng trục RP-SMA, 2D Finite Conductivity).
- **Hội tụ:** Pass `8/12`, `27,877` tetrahedra, `Max Mag. Delta S = 0.01458`.
- **Bluetooth (2.400–2.4835 GHz):** `[2.3882, 2.4953] GHz` (`BW = 107.09 MHz`, `FBW = 4.39%`), phủ **100.0%** (biên dư **+11.78 / +11.82 MHz**).
- **WLAN 5.8 GHz (5.725–5.875 GHz):** `[5.7104, 5.8971] GHz` (`BW = 186.78 MHz`, `FBW = 3.22%`), phủ **100.0%** (biên dư **+14.65 / +22.13 MHz**).
- **Hiệu suất & độ lợi thực:** FR-4 (`η_rad = 69.36% / 64.79%`, `RealG = 3.65 / 6.02 dBi`); đối chứng **Rogers RO4003C** (`η_rad = 92.43% / 95.69%`, `RealG = 5.03 / 7.68 dBi`).
- **Hồ sơ chính:**
  - Báo cáo đồ án HUST: `DuAn_Mabaso2018_CaiTien_Va_BaiBao/BaoCao_DoAn/BaoCao_DoAn_Mabaso2018_CaiTien.docx`
  - Bài báo khoa học IEEE (2 cột): `DuAn_Mabaso2018_CaiTien_Va_BaiBao/BaiBao_KhoaHoc_IEEE/IEEE_DualBand_DGS_Patch_Bluetooth_WLAN.docx`
