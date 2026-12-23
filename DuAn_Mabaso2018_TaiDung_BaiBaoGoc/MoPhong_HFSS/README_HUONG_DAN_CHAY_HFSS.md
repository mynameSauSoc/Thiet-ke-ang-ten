# HƯỚNG DẪN MỞ, KIỂM TRA VÀ CHẠY MÔ PHỎNG HFSS 2020 R1 — BẢN TÁI DỰNG BÀI BÁO GỐC

**Đề tài:** Tái dựng bài báo M. Mabaso & P. Kumar, *"A Dual Band Patch Antenna for Bluetooth and Wireless Local Area Networks Applications"*, *IJMOT*, Vol. 13, No. 5, pp. 393–400, Sept. 2018.

---

## 1. Danh mục file bàn giao trong thư mục này

| File | Chức năng |
|---|---|
| `mabaso2018_orig_hfss2020r1.py` | Script IronPython 2.7 gốc dựng toàn bộ mô hình 3D tham số hóa, gán biên, Wave Port đồng trục, Setup/Sweep và tự động xuất CSV trên ANSYS HFSS 2020 R1 (KHÔNG dùng `pyaedt`). |
| `Mabaso2018_Orig.aedt` | File dự án HFSS 2020 R1 đã dựng sẵn và chạy hội tụ hoàn tất. |
| `S11_dB.csv` | Dữ liệu hệ số phản xạ `|S11|` (dB) từ `2.0–6.5 GHz` (451 điểm, Interpolating sweep). |
| `Smith_S11.csv` / `Zin_ReIm.csv` | Dữ liệu phức `S11` (Smith `Z0 = 50 Ω`) và trở kháng vào `re(Z(1,1))`, `im(Z(1,1))`. |
| `AntParams_Low.csv` / `AntParams_High.csv` / `AntParams_High2.csv` | Bảng tham số bức xạ 3D (`RadiationEfficiency`, `PeakDirectivity`, `PeakGain`, `PeakRealizedGain`, `AcceptedPower`, `RadiatedPower`) ở 3 dải `2.37 / 5.51 / 6.26 GHz`. |
| `Bore_Low.csv` / `Bore_High.csv` / `Bore_High2.csv` | `dB(DirTotal)`, `dB(GainTotal)`, `dB(RealizedGainTotal)` tại hướng thẳng góc `θ = 0°, φ = 0°`. |
| `Pattern_Low.csv` / `Pattern_High.csv` / `Pattern_High2.csv` | Giản đồ bức xạ 2D (`φ = 0°` và `φ = 90°`, gồm cả `RealizedGainPhi` và `RealizedGainTheta` để vẽ **Co-pol vs Cross-pol**; băng thấp `TM₀₁`: `E-plane = YZ (φ=90°)`, `H-plane = XZ (φ=0°)`; băng cao xoay `90°`: `E-plane = XZ (φ=0°)`, `H-plane = YZ (φ=90°)`). |
| `Gain3D_Low.csv` / `Gain3D_High.csv` | Quét toàn cầu `Sphere_3D` tại `2.37` và `5.51 GHz` để xác định góc cực đại 3D $(\theta_{\max}, \phi_{\max})$. |
| `fig01_hinh_hoc_day_du_toa_do.png` | Bản vẽ kỹ thuật đầy đủ 100% tọa độ tâm DGS V11. |
| `conv.txt` / `profile.txt` | Nhật ký hội tụ lưới thích nghi (Pass, số tetrahedra, `Max Mag. Delta S`) và thời gian/RAM thực tế. |

---

## 2. Yêu cầu môi trường & lưu ý đường dẫn (QUAN TRỌNG)

- **Phần mềm:** ANSYS Electromagnetics Suite **2020 R1** (`AnsysEM20.1`).
- **Đường dẫn thuần ASCII không dấu:** Copy toàn bộ thư mục `.py` và `.aedt` vào đường dẫn **không chứa dấu tiếng Việt** (ví dụ `D:\HFSS_Sim\Mabaso2018\orig\`) trước khi chạy script. IronPython 2.7 trên HFSS 2020 R1 sẽ báo lỗi nếu đường dẫn có ký tự Unicode có dấu.
- **Tối ưu RAM (an toàn cho laptop 8 GB RAM):** Mô hình sử dụng bề mặt đồng 2D `Finite Conductivity (copper)` cho `Patch` và `Ground` (tuyệt đối không bật `SolveInside` trên kim loại 3D), `AirPad = 38 mm` (`≥ λ₀/4` tại `2.0 GHz`), `BasisOrder = 1`, `MaxDeltaS = 0.025`. Đỉnh RAM thực đo từ `profile.txt`: **Adaptive Meshing `1.113 GB`**, **Discrete Sweep lưu trường bức xạ `3.039 GB`** (an toàn trên máy 8 GB RAM).

---

## 3. Cách 1: Mở trực tiếp file `.aedt` đã chạy

1. Mở **ANSYS Electronics Desktop 2020 R1**.
2. Chọn `File > Open...` → mở `D:\HFSS_Sim\Mabaso2018\orig\Mabaso2018_Orig.aedt`.
3. Vào cây Project Manager bên trái:
   - Click chuột phải `Results` để xem các đồ thị `S11_dB`, `Smith_S11`, `AntParams_Low`, `AntParams_High`, `Pattern_Low`, `Pattern_High`.
   - Click `HFSS > Validation Check` để kiểm tra toàn bộ tick xanh (3D Model, Boundaries, Excitations, Analysis Setup).

## 4. Cách 2: Chạy lại từ đầu bằng script IronPython 2.7

### Qua giao diện GUI:
1. Mở HFSS 2020 R1.
2. Vào menu `Tools > Run Script...` → chọn `D:\HFSS_Sim\Mabaso2018\orig\mabaso2018_orig_hfss2020r1.py`.
3. Nếu chỉ muốn xem hình 3D trước khi giải, mở file `.py` sửa `RUN_SIMULATION = False`.

### Qua dòng lệnh PowerShell (chạy tự động không cần bấm tay):
```powershell
Start-Process -FilePath "C:\Program Files\AnsysEM\AnsysEM20.1\Win64\ansysedt.exe" `
  -ArgumentList "-iconic","-logfile","D:\HFSS_Sim\Mabaso2018\orig\hfss_run.log","-RunScriptAndExit","D:\HFSS_Sim\Mabaso2018\orig\mabaso2018_orig_hfss2020r1.py" `
  -Wait -PassThru
```
> **Lưu ý:** Không thêm cờ `-ng` khi dùng `-RunScriptAndExit` trên HFSS 2020 R1 (gây lỗi `ExitCode 1`).

---

## 5. Checklist kiểm tra trực quan (Visual Check)

1. Ẩn `AirBox` (`Ctrl+H`) → kiểm tra `Patch` nằm trên mặt `z = 1.5 mm`, `Ground` nằm ở `z = 0 mm` với 3 khe DGS (`Slot_A`, `Slot_B`, `Slot_C`) và lỗ đồng trục `R_out = 2.335 mm` được khoét xuyên sạch.
2. Kiểm tra `CoaxPin` nối thẳng từ `z = -5 mm` lên chạm mặt dưới `Patch` (`z = 1.5 mm`), không chạm `Ground` (`z = 0 mm`), cách điện với `CoaxOuterWall` bằng vòng PTFE `er = 2.1`.
3. Click `Excitations > P1` → xác nhận `WavePortSheet` hình vành khuyên ở đáy đồng trục `z = -5 mm` được đỡ bởi nắp bích PEC `CoaxCap`.
4. Kiểm tra `Boundaries > Cond_Metals` (đồng 2D trên `Patch, Ground`) và `Boundaries > Rad1` (biên bức xạ trên `AirBox`).
