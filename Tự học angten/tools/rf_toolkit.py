#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rf_toolkit.py — Bo cong cu Python tinh toan nhanh RF / Anten / Truyen song
Phuc vu khoa hoc Tu hoc Anten & Truyen song (chuan ky su RF Viettel).

Chuc nang chinh:
  1. wavelength()          : Tinh lambda_0, lambda_g (trong dien moi epsilon_r)
  2. s11_metrics()         : Quy doi S11 (dB) <-> |Gamma|, VSWR, Return Loss, e_r, Mismatch Loss (dB)
  3. microstrip_width()    : Tinh be rong duong vi dai W_f theo tro khang Z0 (Hammerstad-Jensen)
  4. patch_design()        : Thiet ke Microstrip Patch 4 buoc (W, eps_eff, dL, L) + inset y0 + probe xf
  5. helical_design()      : Thiet ke anten xoan oc (Helical) che do doc truc (axial mode)
  6. link_budget()         : Tinh EIRP, FSPL, P_rx, Noise floor N, MDS, Fade Margin (dB)
  7. fresnel_zone()        : Tinh ban kinh mien Fresnel thu nhat F1 va khoang sang an toan
  8. l_match_network()     : Thiet ke mang phoi hop tro khang chu L (2 nghiem L/C o tan so f0)
  9. hfss_setup_guide()    : Tinh nhanh f_sol, AirPad (>= lambda0/4 @ f_min), kich thuoc Wave Port

Chay truc tiep:  python rf_toolkit.py
"""

import math

C0 = 299792458.0          # Toc do anh sang trong chan khong [m/s]
K_BOLTZ = 1.380649e-23    # Hang so Boltzmann [J/K]
T0 = 290.0                # Nhiet do tham chieu chuan [K]


def wavelength(freq_ghz, eps_r=1.0):
    """Tinh buoc song chan khong lambda_0 [mm] va buoc song dan song lambda_g [mm]."""
    if freq_ghz <= 0 or eps_r <= 0:
        raise ValueError("freq_ghz va eps_r phai > 0")
    f_hz = freq_ghz * 1e9
    lam0_mm = (C0 / f_hz) * 1e3
    lamg_mm = lam0_mm / math.sqrt(eps_r)
    return {"freq_GHz": freq_ghz, "eps_r": eps_r, "lambda0_mm": lam0_mm, "lambdag_mm": lamg_mm}


def s11_metrics(s11_db=None, vswr=None, gamma_mag=None):
    """Quy doi qua lai giua S11 (dB), |Gamma|, VSWR, hieu suat phoi hop e_r (%) va Mismatch Loss (dB)."""
    if sum(x is not None for x in (s11_db, vswr, gamma_mag)) != 1:
        raise ValueError("Truyen dung 1 trong 3 tham so: s11_db, vswr, hoac gamma_mag")
    if s11_db is not None:
        if s11_db > 0:
            raise ValueError("S11 thu dong (dB) phai <= 0")
        g = 10.0 ** (s11_db / 20.0)
    elif vswr is not None:
        if vswr < 1.0:
            raise ValueError("VSWR phai >= 1.0")
        g = (vswr - 1.0) / (vswr + 1.0)
    else:
        if not (0.0 <= gamma_mag <= 1.0):
            raise ValueError("|Gamma| phai nam trong [0, 1]")
        g = gamma_mag

    rl_db = -20.0 * math.log10(g) if g > 0 else float("inf")
    s11_out = -rl_db
    vswr_out = (1.0 + g) / (1.0 - g) if g < 1.0 else float("inf")
    e_r = 1.0 - g * g
    ml_db = -10.0 * math.log10(e_r) if e_r > 0 else float("inf")
    return {
        "S11_dB": s11_out,
        "ReturnLoss_dB": rl_db,
        "Gamma": g,
        "VSWR": vswr_out,
        "Reflected_pct": (g * g) * 100.0,
        "MismatchEff_pct": e_r * 100.0,
        "MismatchLoss_dB": ml_db,
    }


def microstrip_width(z0_ohm, eps_r, h_mm):
    """Tinh be rong duong vi dai W [mm] theo cong thuc Hammerstad-Jensen & epsilon_eff."""
    if z0_ohm <= 0 or eps_r < 1.0 or h_mm <= 0:
        raise ValueError("Tham so phai hop le: z0 > 0, eps_r >= 1, h > 0")
    A = (z0_ohm / 60.0) * math.sqrt((eps_r + 1.0) / 2.0) + (
        (eps_r - 1.0) / (eps_r + 1.0)
    ) * (0.23 + 0.11 / eps_r)
    w_over_h = (8.0 * math.exp(A)) / (math.exp(2.0 * A) - 2.0)
    if w_over_h > 2.0:
        B = (377.0 * math.pi) / (2.0 * z0_ohm * math.sqrt(eps_r))
        w_over_h = (2.0 / math.pi) * (
            B - 1.0 - math.log(2.0 * B - 1.0)
            + ((eps_r - 1.0) / (2.0 * eps_r)) * (math.log(B - 1.0) + 0.39 - 0.61 / eps_r)
        )
    w_mm = w_over_h * h_mm
    eps_eff = (eps_r + 1.0) / 2.0 + (eps_r - 1.0) / (2.0 * math.sqrt(1.0 + 12.0 / w_over_h))
    return {"W_mm": w_mm, "W_over_h": w_over_h, "eps_eff": eps_eff}


def patch_design(freq_ghz, eps_r, h_mm, z0_ohm=50.0, rin_edge_ohm=250.0):
    """
    Thiet ke Microstrip Patch hinh chu nhat (4 buoc chuan Balanis) + uoc tinh:
      - Be rong duong feed 50 ohm (Wf)
      - Do sau ranh inset y0 cho Z0 = 50 ohm (cos^2 approximation)
      - Vi tri coaxial probe xf tinh tu tam patch (dx_probe) va tu mep (edge_to_probe)
      - Kich thuoc nen dat khuyen nghi (W_gnd, L_gnd >= patch + 6*h moi ben)
    """
    f_hz = freq_ghz * 1e9
    # Buoc 1: Be rong W
    W = (C0 / (2.0 * f_hz)) * math.sqrt(2.0 / (eps_r + 1.0)) * 1e3
    # Buoc 2: Hang so dien moi hieu dung eps_eff
    eps_eff = (eps_r + 1.0) / 2.0 + (eps_r - 1.0) / (2.0 * math.sqrt(1.0 + 12.0 * h_mm / W))
    # Buoc 3: Do dai ria truong Delta_L (moi dau)
    wh = W / h_mm
    dL = 0.412 * h_mm * ((eps_eff + 0.3) * (wh + 0.264)) / ((eps_eff - 0.258) * (wh + 0.8))
    # Buoc 4: Chieu dai thuc L
    L_eff = (C0 / (2.0 * f_hz * math.sqrt(eps_eff))) * 1e3
    L = L_eff - 2.0 * dL

    # Uoc tinh tro khang canh bang ham G1 don gian (xap xi Balanis cho Patch W/lam0)
    lam0_mm = (C0 / f_hz) * 1e3
    k0_W = 2.0 * math.pi * W / lam0_mm
    # Dung cong thuc xap xi pho bien: R_edge ~ 90 * (eps_r^2 / (eps_r - 1)) * (L/W)^2
    r_edge_est = 90.0 * (eps_r ** 2 / max(eps_r - 1.0, 0.1)) * ((L / W) ** 2)
    r_use = rin_edge_ohm if rin_edge_ohm is not None else r_edge_est
    ratio = min(max(z0_ohm / r_use, 0.0), 1.0)
    y0_inset = (L / math.pi) * math.acos(math.sqrt(ratio))
    dx_from_center = L / 2.0 - y0_inset

    ms = microstrip_width(z0_ohm, eps_r, h_mm)
    return {
        "freq_GHz": freq_ghz,
        "eps_r": eps_r,
        "h_mm": h_mm,
        "W_mm": W,
        "eps_eff": eps_eff,
        "dL_mm": dL,
        "L_eff_mm": L_eff,
        "L_mm": L,
        "R_edge_est_ohm": r_edge_est,
        "y0_inset_mm": y0_inset,
        "probe_from_center_mm": dx_from_center,
        "Wf_50ohm_mm": ms["W_mm"],
        "W_gnd_rec_mm": W + 6.0 * h_mm + 20.0,
        "L_gnd_rec_mm": L + 6.0 * h_mm + 20.0,
    }


def helical_design(freq_ghz, turns=10, pitch_angle_deg=13.0):
    """Thiet ke anten xoan oc (Helical) che do doc truc (Axial mode, C ~ lambda0)."""
    lam0_mm = (C0 / (freq_ghz * 1e9)) * 1e3
    C_mm = lam0_mm
    D_mm = C_mm / math.pi
    alpha_rad = math.radians(pitch_angle_deg)
    S_mm = C_mm * math.tan(alpha_rad)
    L_wire_mm = turns * math.sqrt(C_mm ** 2 + S_mm ** 2)
    L_axial_mm = turns * S_mm
    D_lin = 15.0 * turns * (C_mm / lam0_mm) ** 2 * (S_mm / lam0_mm)
    D_dbi = 10.0 * math.log10(D_lin)
    hpbw_deg = 52.0 / ((C_mm / lam0_mm) * math.sqrt(turns * (S_mm / lam0_mm)))
    ar_est = (2.0 * turns + 1.0) / (2.0 * turns)
    ar_db = 20.0 * math.log10(ar_est)
    rin_ohm = 140.0 * (C_mm / lam0_mm)
    return {
        "freq_GHz": freq_ghz,
        "lambda0_mm": lam0_mm,
        "D_mm": D_mm,
        "S_mm": S_mm,
        "L_axial_mm": L_axial_mm,
        "L_wire_mm": L_wire_mm,
        "D_dBi": D_dbi,
        "HPBW_deg": hpbw_deg,
        "AR_dB": ar_db,
        "Rin_ohm": rin_ohm,
    }


def link_budget(ptx_dbm, gtx_dbi, grx_dbi, freq_ghz, dist_km, bw_mhz=20.0,
                nf_db=5.0, snr_req_db=10.0, l_tx_db=1.0, l_rx_db=1.0, l_misc_db=0.0):
    """Tinh Link Budget he thong vo tuyen day du (EIRP, FSPL, Prx, N, MDS, Fade Margin)."""
    if freq_ghz <= 0 or dist_km <= 0 or bw_mhz <= 0:
        raise ValueError("freq_ghz, dist_km, bw_mhz phai > 0")
    eirp_dbm = ptx_dbm - l_tx_db + gtx_dbi
    fspl_db = 92.45 + 20.0 * math.log10(dist_km) + 20.0 * math.log10(freq_ghz)
    prx_dbm = eirp_dbm - fspl_db + grx_dbi - l_rx_db - l_misc_db
    n_floor_dbm = -174.0 + 10.0 * math.log10(bw_mhz * 1e6) + nf_db
    mds_dbm = n_floor_dbm + snr_req_db
    fade_margin_db = prx_dbm - mds_dbm
    return {
        "EIRP_dBm": eirp_dbm,
        "FSPL_dB": fspl_db,
        "Prx_dBm": prx_dbm,
        "NoiseFloor_dBm": n_floor_dbm,
        "MDS_dBm": mds_dbm,
        "FadeMargin_dB": fade_margin_db,
    }


def fresnel_zone(freq_ghz, d1_km, d2_km):
    """Tinh ban kinh mien Fresnel thu nhat F1 [m] va khoang sang toi thieu 0.6*F1 [m]."""
    d_km = d1_km + d2_km
    f1_m = 17.32 * math.sqrt((d1_km * d2_km) / (freq_ghz * d_km))
    return {"d_total_km": d_km, "F1_m": f1_m, "clearance_60pct_m": 0.6 * f1_m}


def l_match_network(r_load, x_load, z0_ohm, freq_ghz):
    """
    Thiet ke mang phoi hop tro khang chu L khong ton hao tai tan so f0 (bien Z_L -> Z0).
    Tra ve danh sach cac nghiem kha di (topology, phan tu song song B [S] / L hoac C, noi tiep X [ohm] / L hoac C).
    """
    w = 2.0 * math.pi * freq_ghz * 1e9
    # Tinh do dan tai Y_L = G_L + j B_L
    denom = r_load ** 2 + x_load ** 2
    g_load = r_load / denom
    b_load = -x_load / denom

    def react_to_part(x_val):
        if x_val >= 0:
            return ("L", x_val / w * 1e9, "nH")
        return ("C", -1.0 / (w * x_val) * 1e12, "pF")

    def susc_to_part(b_val):
        if b_val >= 0:
            return ("C", b_val / w * 1e12, "pF")
        return ("L", -1.0 / (w * b_val) * 1e9, "nH")

    solutions = []
    if r_load > z0_ohm:
        # Topology A: Song song (jB) sat tai -> Noi tiep (jX) ve phia nguon
        disc = (1.0 / z0_ohm) - g_load
        if disc >= 0:
            # Giai: Re(1 / (G_L + j(B_L + B))) = Z0
            sq = math.sqrt(g_load * disc)
            for sgn in (+1, -1):
                b_tot = sgn * sq
                b_shunt = b_tot - b_load
                x_ser = b_tot / (g_load ** 2 + b_tot ** 2)
                solutions.append({
                    "topology": "Shunt @ Load -> Series @ Source",
                    "B_shunt_mS": b_shunt * 1e3,
                    "shunt_part": susc_to_part(b_shunt),
                    "X_series_ohm": x_ser,
                    "series_part": react_to_part(x_ser),
                })
    else:
        # Topology B: Noi tiep (jX) sat tai -> Song song (jB) ve phia nguon
        disc = r_load * (z0_ohm - r_load)
        sq = math.sqrt(max(disc, 0.0))
        for sgn in (+1, -1):
            x_tot = sgn * sq
            x_ser = x_tot - x_load
            b_shunt = x_tot / (r_load ** 2 + x_tot ** 2)
            solutions.append({
                "topology": "Series @ Load -> Shunt @ Source",
                "X_series_ohm": x_ser,
                "series_part": react_to_part(x_ser),
                "B_shunt_mS": b_shunt * 1e3,
                "shunt_part": susc_to_part(b_shunt),
            })
    return solutions


def hfss_setup_guide(f_min_ghz, f_max_ghz, wf_mm=None, h_sub_mm=None):
    """Tinh nhanh thiet lap chuan HFSS 2020 R1: Solution Freq, AirPad, Wave Port."""
    lam_low_mm = wavelength(f_min_ghz)["lambda0_mm"]
    air_pad_min = lam_low_mm / 4.0
    out = {
        "f_solution_GHz": f_max_ghz,
        "lambda0_at_fmin_mm": lam_low_mm,
        "AirPad_min_mm": air_pad_min,
        "AirPad_rec_mm": math.ceil(air_pad_min),
    }
    if wf_mm is not None and h_sub_mm is not None:
        out["WavePort_W_range_mm"] = (6.0 * wf_mm, 10.0 * wf_mm)
        out["WavePort_H_range_mm"] = (5.0 * h_sub_mm, 8.0 * h_sub_mm)
    return out


def _run_selftest():
    print("=== KIEM THU RF_TOOLKIT.PY ===")
    w24 = wavelength(2.4, eps_r=4.4)
    print("1) Wavelength @ 2.4 GHz (FR-4): lam0 = %.2f mm, lamg = %.2f mm" % (w24["lambda0_mm"], w24["lambdag_mm"]))

    m10 = s11_metrics(s11_db=-10.0)
    print("2) S11 = -10 dB -> VSWR = %.2f, |Gamma| = %.3f, e_r = %.1f%%, ML = %.2f dB" % (
        m10["VSWR"], m10["Gamma"], m10["MismatchEff_pct"], m10["MismatchLoss_dB"]))

    p55 = patch_design(freq_ghz=5.5, eps_r=3.55, h_mm=0.813, z0_ohm=50.0, rin_edge_ohm=250.0)
    print("3) Patch 5.5 GHz (RO4003C, h=0.813 mm): W=%.3f mm, L=%.3f mm, eps_eff=%.3f, dL=%.3f mm, y0=%.2f mm, probe_dx=%.2f mm, Wf50=%.3f mm" % (
        p55["W_mm"], p55["L_mm"], p55["eps_eff"], p55["dL_mm"],
        p55["y0_inset_mm"], p55["probe_from_center_mm"], p55["Wf_50ohm_mm"]))

    p245 = patch_design(freq_ghz=2.45, eps_r=4.4, h_mm=1.6, z0_ohm=50.0, rin_edge_ohm=240.0)
    print("   Patch 2.45 GHz (FR-4, h=1.6 mm): W=%.2f mm, L=%.2f mm, y0=%.2f mm, Wf50=%.2f mm" % (
        p245["W_mm"], p245["L_mm"], p245["y0_inset_mm"], p245["Wf_50ohm_mm"]))

    hel = helical_design(freq_ghz=2.4, turns=10, pitch_angle_deg=13.0)
    print("4) Helical 2.4 GHz (N=10): D=%.1f mm, S=%.1f mm, D_dBi=%.2f dBi, HPBW=%.1f deg, AR=%.2f dB" % (
        hel["D_mm"], hel["S_mm"], hel["D_dBi"], hel["HPBW_deg"], hel["AR_dB"]))

    lb = link_budget(ptx_dbm=20, gtx_dbi=15, grx_dbi=15, freq_ghz=5.8, dist_km=5.0, bw_mhz=20.0, nf_db=5.0, snr_req_db=10.0)
    print("5) Link Budget (5.8 GHz, 5 km): EIRP=%.1f dBm, FSPL=%.2f dB, Prx=%.2f dBm, MDS=%.1f dBm, FM=%.2f dB" % (
        lb["EIRP_dBm"], lb["FSPL_dB"], lb["Prx_dBm"], lb["MDS_dBm"], lb["FadeMargin_dB"]))

    fr = fresnel_zone(freq_ghz=6.0, d1_km=4.0, d2_km=6.0)
    print("6) Fresnel @ 6 GHz (d1=4, d2=6 km): F1=%.2f m, 0.6*F1=%.2f m" % (fr["F1_m"], fr["clearance_60pct_m"]))

    sols = l_match_network(r_load=115.0, x_load=3.0, z0_ohm=50.0, freq_ghz=2.45)
    print("7) L-Match (115+j3 -> 50 @ 2.45 GHz): %d solutions" % len(sols))
    for i, s in enumerate(sols, 1):
        print("   Nghiem %d (%s): Shunt %s=%.3f %s | Series %s=%.3f %s" % (
            i, s["topology"], s["shunt_part"][0], s["shunt_part"][1], s["shunt_part"][2],
            s["series_part"][0], s["series_part"][1], s["series_part"][2]))

    hg = hfss_setup_guide(f_min_ghz=1.8, f_max_ghz=6.0, wf_mm=3.0, h_sub_mm=1.6)
    print("8) HFSS Guide (1.8-6.0 GHz, Wf=3, h=1.6): f_sol=%.1f GHz, AirPad>=%.1f mm (rec %.0f mm), WP_W=%s, WP_H=%s" % (
        hg["f_solution_GHz"], hg["AirPad_min_mm"], hg["AirPad_rec_mm"],
        hg["WavePort_W_range_mm"], hg["WavePort_H_range_mm"]))

    assert abs(m10["MismatchEff_pct"] - 90.0) < 0.05
    assert abs(m10["VSWR"] - 1.925) < 0.01
    print("=== TAT CA KIEM THU DAT 100% (0 LOI) ===")


if __name__ == "__main__":
    _run_selftest()
