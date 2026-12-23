# Antenna Design Projects & Reports

Repository tổng hợp các **dự án thiết kế, mô phỏng điện từ toàn sóng (ANSYS HFSS 2020 R1)**, **báo cáo đồ án** và **bài báo khoa học định dạng IEEE** đã hoàn thiện.

## Danh mục dự án

| Thư mục / Tệp | Nội dung chính |
|---|---|
| `DuAn_Mabaso2018_TaiDung_BaiBaoGoc/` | **Tái dựng mô phỏng HFSS 2020 R1** bài báo *Mabaso & Kumar (IJMOT, 2018)* — cấu hình **V11**, gồm mã nguồn `.py` (IronPython 2.7), dự án `.aedt`, dữ liệu `.csv`, 4 đồ thị 300 DPI và báo cáo mô phỏng tái dựng (`Bao_Cao_Mo_Phong_Tai_Dung.docx`). |
| `DuAn_Mabaso2018_CaiTien_Va_BaiBao/` | **Thiết kế cải tiến phủ kín 100% Bluetooth (2.4 GHz) & WLAN (5.8 GHz)** — gồm mô phỏng HFSS `.aedt`/`.py`/`.csv` (*Design Evolution*, *Parametric Study*, dung sai `εr` & đối chứng *Rogers RO4003C*), **Báo cáo đồ án chuẩn HUST** (`BaoCao_DoAn/BaoCao_DoAn_Mabaso2018_CaiTien.docx`), tóm tắt kỹ thuật, 20 câu hỏi phản biện và **Bài báo khoa học IEEE 2 cột** (`BaiBao_KhoaHoc_IEEE/IEEE_DualBand_DGS_Patch_Bluetooth_WLAN.docx`). |
| `DO_AN_TOT_NGHIEP_ANG_TEN_CP_BANG_KEP_HUST.docx` | Báo cáo đồ án tốt nghiệp ăng-ten bù phân cực tròn băng kép (*Liang et al., IEEE AWPL 2015*, chuẩn HUST). |
| `A_Dual-Band_CP_Complementary_Antenna_Polished_TWP.docx` | Bản thảo bài báo tiếng Anh biên tập theo chuẩn TWP (*Liang et al., 2015*). |
| `sim/`, `docs/` | Mã nguồn HFSS `Liang2015_DualBand_CP_Complementary_HFSS2020R1.py` và mã nguồn xây dựng báo cáo đồ án CP băng kép. |

## Tóm tắt kết quả nổi bật (Mabaso 2018 — Bản cải tiến)

- **Phần mềm:** ANSYS HFSS 2020 R1 (DrivenModal, Wave Port đồng trục RP-SMA).
- **Hội tụ:** Pass `8/12`, `27,877` tetrahedra, `Max Mag. Delta S = 0.01458`.
- **Bluetooth (2.400–2.4835 GHz):** `2.3882–2.4953 GHz` (`BW = 107.09 MHz`, `FBW = 4.39%`), phủ **100.0%** (biên dư **+11.78 / +11.82 MHz**).
- **WLAN 5.8 GHz (5.725–5.875 GHz):** `5.7104–5.8971 GHz` (`BW = 186.78 MHz`, `FBW = 3.22%`), phủ **100.0%** (biên dư **+14.65 / +22.13 MHz**).
- **Độ lợi thực & hiệu suất bức xạ:** FR-4 (`3.65 / 6.02 dBi`, `69.36% / 64.79%`); đối chứng **Rogers RO4003C** (`5.03 / 7.68 dBi`, `92.43% / 95.69%`).
