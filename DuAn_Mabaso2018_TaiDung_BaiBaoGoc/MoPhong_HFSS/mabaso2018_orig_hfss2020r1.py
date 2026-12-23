# -*- coding: utf-8 -*-
"""
M. Mabaso & P. Kumar (IJMOT, Vol. 13, No. 5, Sept. 2018, pp. 393-400)
"A Dual Band Patch Antenna for Bluetooth and Wireless Local Area Networks Applications"
Goi orig (BAN CHOT) - Tai dung trung thuc bai bao goc tren ANSYS HFSS 2020 R1 (AnsysEM 20.1).

Kich thuoc Table 1 (chinh xac 100%):
- FR-4: er = 4.4, tan_delta = 0.02 [SUY LUAN], H_sub = 1.5 mm
- Ground/Substrate: Lg = 50 mm, Wg = 50 mm
- Patch: Lp = 25 mm, Wp = 25 mm
- Coaxial SMA probe: xf = -1 mm, yf = 6.5 mm, ri = 0.65 mm, ro = 2.335 mm (PTFE er = 2.1 [SUY LUAN])
- Slot A (doc, 20 x 3 mm): tam (-18.5, 9.0) mm [SUY LUAN tu Fig. 1(b) & Fig. 3(b)]
- Slot B (ngang, 20 x 3 mm): tam (-10.0, -7.6) mm [SUY LUAN tu Fig. 1(b) & hieu chinh khop f1 = 2.37 GHz]
- Slot C (elip ban truc 5 x 3 mm, full 10 x 6 mm, KHONG xoay / rotC=0): tam (13.5, 0.0) mm [SUY LUAN - V11]
  -> Khop f1 = 2.370 GHz (-20.50 dB) & trung khit dinh do thuc nghiem VNA f2 = 5.510 GHz (-34.73 dB) tren Fig. 4!

GHI CHU VISUAL CHECK 3D (KHONG CAN CHAY MO PHONG):
  Doi RUN_SIMULATION = False o dong 34 neu chi muon dung lai hinh hoc 3D de kiem tra bang mat.

Tuan thu nghiem ngat IronPython 2.7 (KHONG pyaedt, KHONG f-string, ASCII thuan, RAM Adaptive 1.11 GB / Sweep 3.04 GB).
"""

import os
import time
import traceback
import ScriptEnv

WORK_DIR = "D:/HFSS_Sim/Mabaso2018/orig"
PROJ_PATH = WORK_DIR + "/Mabaso2018_Orig.aedt"
OUT_DIR = WORK_DIR + "/results"
LOG_FILE = OUT_DIR + "/run_status.txt"
DESIGN_NAME = "Mabaso2018_Orig_orig"

RUN_SIMULATION = True
EXPORT_CSV = True

SUB_NAME = "FR4_Mabaso"
SUB_ER = 4.4
SUB_TAND = 0.02

PTFE_NAME = "PTFE_SMA"
PTFE_ER = 2.1
PTFE_TAND = 0.0002

PARAMS = [
    ("Lg", "50mm"),
    ("Wg", "50mm"),
    ("H_sub", "1.5mm"),
    ("Lp", "25mm"),
    ("Wp", "25mm"),
    ("Xf", "-1mm"),
    ("Yf", "6.5mm"),
    ("R_in", "0.65mm"),
    ("R_out", "2.335mm"),
    ("L_coax", "5mm"),
    ("T_wall", "0.4mm"),
    ("L_slot", "20mm"),
    ("W_slot", "3mm"),
    ("X_slotA", "-18.5mm"),
    ("Y_slotA", "9mm"),
    ("X_slotB", "-10mm"),
    ("Y_slotB", "-7.6mm"),
    ("Ell_maj", "5mm"),
    ("Ell_min", "3mm"),
    ("X_slotC", "13.5mm"),
    ("Y_slotC", "0mm"),
    ("AirPad", "38mm"),
]


def log_msg(text):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    if not os.path.exists(OUT_DIR):
        os.makedirs(OUT_DIR)
    f = open(LOG_FILE, "a")
    f.write("[{0}] {1}\n".format(ts, text))
    f.close()


def sheet_attrs(name, color, transp=0.2):
    return [
        "NAME:Attributes", "Name:=", name, "Flags:=", "", "Color:=", color, "Transparency:=", transp,
        "PartCoordinateSystem:=", "Global", "UDMId:=", "",
        "MaterialValue:=", "\"vacuum\"", "SurfaceMaterialValue:=", "\"\"",
        "SolveInside:=", True, "IsMaterialEditable:=", True,
        "UseMaterialAppearance:=", False, "IsLightweight:=", False,
    ]


def solid_attrs(name, mat_name, color, transp=0.2, solve_inside=True):
    return [
        "NAME:Attributes", "Name:=", name, "Flags:=", "", "Color:=", color, "Transparency:=", transp,
        "PartCoordinateSystem:=", "Global", "UDMId:=", "",
        "MaterialValue:=", "\"{0}\"".format(mat_name), "SurfaceMaterialValue:=", "\"\"",
        "SolveInside:=", solve_inside, "IsMaterialEditable:=", True,
        "UseMaterialAppearance:=", False, "IsLightweight:=", False,
    ]


def add_diel_material(oDefMgr, name, er, tand):
    if not oDefMgr.DoesMaterialExist(name):
        oDefMgr.AddMaterial([
            "NAME:{0}".format(name), "CoordinateSystemType:=", "Cartesian",
            ["NAME:AttachedData"], ["NAME:ModifierData"],
            "permittivity:=", str(er), "conductivity:=", "0",
            "dielectric_loss_tangent:=", str(tand),
        ])


def export_report(oReport, r_name, r_type, d_type, sol, ctx, fam, comp):
    try:
        oReport.CreateReport(r_name, r_type, d_type, sol, ctx, fam, comp, [])
        if RUN_SIMULATION and EXPORT_CSV:
            csv_p = (OUT_DIR + "/{0}.csv".format(r_name)).replace("\\", "/")
            oReport.ExportToFile(r_name, csv_p)
            log_msg("EXPORTED " + r_name)
    except Exception as exc:
        log_msg("ERR report {0}: {1}".format(r_name, exc))


def main():
    if not os.path.exists(OUT_DIR):
        os.makedirs(OUT_DIR)
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)

    log_msg("START build " + DESIGN_NAME)
    ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
    oDesktop.RestoreWindow()
    oProject = oDesktop.NewProject()
    oProject.InsertDesign("HFSS", DESIGN_NAME, "DrivenModal", "")
    oDesign = oProject.SetActiveDesign(DESIGN_NAME)
    oEditor = oDesign.SetActiveEditor("3D Modeler")
    oEditor.SetModelUnits(["NAME:Units Parameter", "Units:=", "mm", "Rescale:=", False])

    new_props = ["NAME:NewProps"]
    for vname, vval in PARAMS:
        new_props.append(["NAME:{0}".format(vname), "PropType:=", "VariableProp", "UserDef:=", True, "Value:=", vval])
    oDesign.ChangeProperty(["NAME:AllTabs", ["NAME:LocalVariableTab", ["NAME:PropServers", "LocalVariables"], new_props]])

    oDefMgr = oProject.GetDefinitionManager()
    add_diel_material(oDefMgr, SUB_NAME, SUB_ER, SUB_TAND)
    add_diel_material(oDefMgr, PTFE_NAME, PTFE_ER, PTFE_TAND)

    # Substrate & via cut
    oEditor.CreateBox(
        ["NAME:BoxParameters", "XPosition:=", "-Lg/2", "YPosition:=", "-Wg/2", "ZPosition:=", "0mm",
         "XSize:=", "Lg", "YSize:=", "Wg", "ZSize:=", "H_sub"],
        solid_attrs("Substrate", SUB_NAME, "(0 140 60)", 0.45, True),
    )
    oEditor.CreateCylinder(
        ["NAME:CylinderParameters", "XCenter:=", "Xf", "YCenter:=", "Yf", "ZCenter:=", "0mm",
         "Radius:=", "R_in", "Height:=", "H_sub", "WhichAxis:=", "Z", "NumSides:=", "0"],
        solid_attrs("Sub_ViaCut", "vacuum", "(255 255 255)", 0.2, True),
    )
    oEditor.Subtract(["NAME:Selections", "Blank Parts:=", "Substrate", "Tool Parts:=", "Sub_ViaCut"],
                     ["NAME:SubtractParameters", "KeepOriginals:=", False])

    # Patch (2D sheet z = H_sub)
    oEditor.CreateRectangle(
        ["NAME:RectangleParameters", "IsCovered:=", True, "XStart:=", "-Lp/2", "YStart:=", "-Wp/2",
         "ZStart:=", "H_sub", "Width:=", "Lp", "Height:=", "Wp", "WhichAxis:=", "Z"],
        sheet_attrs("Patch", "(210 110 20)", 0.1),
    )

    # Ground + coax hole + DGS Slot A, B, C
    oEditor.CreateRectangle(
        ["NAME:RectangleParameters", "IsCovered:=", True, "XStart:=", "-Lg/2", "YStart:=", "-Wg/2",
         "ZStart:=", "0mm", "Width:=", "Lg", "Height:=", "Wg", "WhichAxis:=", "Z"],
        sheet_attrs("Ground", "(150 150 150)", 0.2),
    )
    oEditor.CreateCircle(
        ["NAME:CircleParameters", "IsCovered:=", True, "XCenter:=", "Xf", "YCenter:=", "Yf",
         "ZCenter:=", "0mm", "Radius:=", "R_out", "WhichAxis:=", "Z", "NumSegments:=", "0"],
        sheet_attrs("Gnd_CoaxHole", "(255 255 255)", 0.2),
    )
    oEditor.CreateRectangle(
        ["NAME:RectangleParameters", "IsCovered:=", True,
         "XStart:=", "X_slotA - W_slot/2", "YStart:=", "Y_slotA - L_slot/2",
         "ZStart:=", "0mm", "Width:=", "W_slot", "Height:=", "L_slot", "WhichAxis:=", "Z"],
        sheet_attrs("Slot_A", "(255 255 255)", 0.2),
    )
    oEditor.CreateRectangle(
        ["NAME:RectangleParameters", "IsCovered:=", True,
         "XStart:=", "X_slotB - L_slot/2", "YStart:=", "Y_slotB - W_slot/2",
         "ZStart:=", "0mm", "Width:=", "L_slot", "Height:=", "W_slot", "WhichAxis:=", "Z"],
        sheet_attrs("Slot_B", "(255 255 255)", 0.2),
    )
    # Slot C ellipse (semi-axes 5 x 3 mm, rotC = 0 deg -> major axis along X, matching V11)
    oEditor.CreateEllipse(
        ["NAME:EllipseParameters", "IsCovered:=", True, "XCenter:=", "X_slotC", "YCenter:=", "Y_slotC",
         "ZCenter:=", "0mm", "WhichAxis:=", "Z", "MajRadius:=", "Ell_maj",
         "Ratio:=", "Ell_min/Ell_maj", "NumSegments:=", "0"],
        sheet_attrs("Slot_C", "(255 255 255)", 0.2),
    )

    oEditor.Subtract(
        ["NAME:Selections", "Blank Parts:=", "Ground", "Tool Parts:=", "Gnd_CoaxHole,Slot_A,Slot_B,Slot_C"],
        ["NAME:SubtractParameters", "KeepOriginals:=", False],
    )

    # Coaxial SMA probe + PTFE + PEC shield + PEC backing cap + annular Wave Port
    oEditor.CreateCylinder(
        ["NAME:CylinderParameters", "XCenter:=", "Xf", "YCenter:=", "Yf", "ZCenter:=", "-L_coax",
         "Radius:=", "R_in", "Height:=", "L_coax + H_sub", "WhichAxis:=", "Z", "NumSides:=", "0"],
        solid_attrs("CoaxPin", "copper", "(220 130 40)", 0.0, False),
    )
    oEditor.CreateCylinder(
        ["NAME:CylinderParameters", "XCenter:=", "Xf", "YCenter:=", "Yf", "ZCenter:=", "-L_coax",
         "Radius:=", "R_out", "Height:=", "L_coax", "WhichAxis:=", "Z", "NumSides:=", "0"],
        solid_attrs("CoaxDielectric", PTFE_NAME, "(235 235 245)", 0.35, True),
    )
    oEditor.CreateCylinder(
        ["NAME:CylinderParameters", "XCenter:=", "Xf", "YCenter:=", "Yf", "ZCenter:=", "-L_coax",
         "Radius:=", "R_in", "Height:=", "L_coax", "WhichAxis:=", "Z", "NumSides:=", "0"],
        solid_attrs("PTFE_Cut", "vacuum", "(255 255 255)", 0.2, True),
    )
    oEditor.Subtract(["NAME:Selections", "Blank Parts:=", "CoaxDielectric", "Tool Parts:=", "PTFE_Cut"],
                     ["NAME:SubtractParameters", "KeepOriginals:=", False])
    oEditor.CreateCylinder(
        ["NAME:CylinderParameters", "XCenter:=", "Xf", "YCenter:=", "Yf", "ZCenter:=", "-L_coax",
         "Radius:=", "R_out + T_wall", "Height:=", "L_coax", "WhichAxis:=", "Z", "NumSides:=", "0"],
        solid_attrs("CoaxOuterWall", "pec", "(190 165 55)", 0.15, False),
    )
    oEditor.CreateCylinder(
        ["NAME:CylinderParameters", "XCenter:=", "Xf", "YCenter:=", "Yf", "ZCenter:=", "-L_coax",
         "Radius:=", "R_out", "Height:=", "L_coax", "WhichAxis:=", "Z", "NumSides:=", "0"],
        solid_attrs("OuterWall_Cut", "vacuum", "(255 255 255)", 0.2, True),
    )
    oEditor.Subtract(["NAME:Selections", "Blank Parts:=", "CoaxOuterWall", "Tool Parts:=", "OuterWall_Cut"],
                     ["NAME:SubtractParameters", "KeepOriginals:=", False])
    oEditor.CreateCylinder(
        ["NAME:CylinderParameters", "XCenter:=", "Xf", "YCenter:=", "Yf", "ZCenter:=", "-L_coax - 1mm",
         "Radius:=", "R_out + T_wall", "Height:=", "1mm", "WhichAxis:=", "Z", "NumSides:=", "0"],
        solid_attrs("CoaxCap", "pec", "(160 140 50)", 0.1, False),
    )
    oEditor.CreateCircle(
        ["NAME:CircleParameters", "IsCovered:=", True, "XCenter:=", "Xf", "YCenter:=", "Yf",
         "ZCenter:=", "-L_coax", "Radius:=", "R_out", "WhichAxis:=", "Z", "NumSegments:=", "0"],
        sheet_attrs("WavePortSheet", "(255 0 0)", 0.1),
    )
    oEditor.CreateCircle(
        ["NAME:CircleParameters", "IsCovered:=", True, "XCenter:=", "Xf", "YCenter:=", "Yf",
         "ZCenter:=", "-L_coax", "Radius:=", "R_in", "WhichAxis:=", "Z", "NumSegments:=", "0"],
        sheet_attrs("WavePort_Inner", "(255 255 255)", 0.1),
    )
    oEditor.Subtract(["NAME:Selections", "Blank Parts:=", "WavePortSheet", "Tool Parts:=", "WavePort_Inner"],
                     ["NAME:SubtractParameters", "KeepOriginals:=", False])

    # AirBox
    oEditor.CreateBox(
        ["NAME:BoxParameters", "XPosition:=", "-Lg/2 - AirPad", "YPosition:=", "-Wg/2 - AirPad",
         "ZPosition:=", "-L_coax - AirPad", "XSize:=", "Lg + 2*AirPad",
         "YSize:=", "Wg + 2*AirPad", "ZSize:=", "H_sub + L_coax + 2*AirPad"],
        solid_attrs("AirBox", "vacuum", "(128 160 255)", 0.94, True),
    )

    # Boundaries & Port
    oBoundary = oDesign.GetModule("BoundarySetup")
    oBoundary.AssignFiniteCond([
        "NAME:Cond_Metals", "Objects:=", ["Patch", "Ground"], "UseMaterial:=", True,
        "Material:=", "copper", "UseThickness:=", False, "Roughness:=", "0um",
        "InfGroundPlane:=", False, "IsTwoSided:=", False, "IsInternal:=", True,
    ])
    oBoundary.AssignRadiation(["NAME:Rad1", "Objects:=", ["AirBox"], "IsFssReference:=", False, "IsForPML:=", False])
    oBoundary.AssignWavePort([
        "NAME:P1", "Objects:=", ["WavePortSheet"], "NumModes:=", 1,
        "UseLineModeAlignment:=", False, "DoDeembed:=", False, "RenormalizeAllTerminals:=", True,
        ["NAME:Modes", ["NAME:Mode1", "ModeNum:=", 1, "UseIntLine:=", False,
                        "CharImp:=", "Zpi", "RenormImp:=", "50ohm"]],
        "ShowReporterFilter:=", False, "ReporterFilter:=", [True], "UseAnalyticAlignment:=", False,
    ])

    oMesh = oDesign.GetModule("MeshSetup")
    oMesh.AssignLengthOp([
        "NAME:Patch_Mesh", "RefineInside:=", False, "Objects:=", ["Patch"],
        "RestrictLength:=", True, "MaxLength:=", "3.5mm",
    ])

    oAnalysis = oDesign.GetModule("AnalysisSetup")
    oAnalysis.InsertSetup("HfssDriven", [
        "NAME:Setup1", "IsEnabled:=", True, "Frequency:=", "5.8GHz",
        "MaxDeltaS:=", 0.025, "MaximumPasses:=", 12, "MinimumPasses:=", 2,
        "MinimumConvergedPasses:=", 2, "PercentRefinement:=", 25, "BasisOrder:=", 1,
        "DoLambdaRefine:=", True, "DoMaterialLambda:=", True, "SetLambdaTarget:=", False,
        "Target:=", 0.3333, "UseMaxTetIncrease:=", False, "PortAccuracy:=", 2,
        "UseABCOnPort:=", False, "SetPortMinMaxTri:=", False, "UseDomains:=", False,
        "UseIterativeSolver:=", False, "SaveRadFieldsOnly:=", False, "SaveAnyFields:=", True,
    ])

    oAnalysis.InsertFrequencySweep("Setup1", [
        "NAME:Sweep_S11", "IsEnabled:=", True, "RangeType:=", "LinearStep",
        "RangeStart:=", "2.0GHz", "RangeEnd:=", "6.5GHz", "RangeStep:=", "0.01GHz",
        "Type:=", "Interpolating", "SaveFields:=", False, "SaveRadFields:=", False,
        "InterpTolerance:=", 0.5, "InterpMaxSolns:=", 250, "InterpMinSolns:=", 0,
        "InterpMinSubranges:=", 1, "ExtrapToDC:=", False,
    ])
    # Discrete sweeps with SaveFields=True & SaveRadFields=True (matched to V11 peaks: 2.37, 5.51, 6.26 GHz)
    oAnalysis.InsertFrequencySweep("Setup1", [
        "NAME:Sweep_FF_Low", "IsEnabled:=", True, "RangeType:=", "LinearStep",
        "RangeStart:=", "2.31GHz", "RangeEnd:=", "2.43GHz", "RangeStep:=", "0.02GHz",
        "Type:=", "Discrete", "SaveFields:=", True, "SaveRadFields:=", True, "ExtrapToDC:=", False,
    ])
    oAnalysis.InsertFrequencySweep("Setup1", [
        "NAME:Sweep_FF_High", "IsEnabled:=", True, "RangeType:=", "LinearStep",
        "RangeStart:=", "5.42GHz", "RangeEnd:=", "5.60GHz", "RangeStep:=", "0.03GHz",
        "Type:=", "Discrete", "SaveFields:=", True, "SaveRadFields:=", True, "ExtrapToDC:=", False,
    ])
    oAnalysis.InsertFrequencySweep("Setup1", [
        "NAME:Sweep_FF_High2", "IsEnabled:=", True, "RangeType:=", "LinearStep",
        "RangeStart:=", "6.20GHz", "RangeEnd:=", "6.32GHz", "RangeStep:=", "0.06GHz",
        "Type:=", "Discrete", "SaveFields:=", True, "SaveRadFields:=", True, "ExtrapToDC:=", False,
    ])

    oRad = oDesign.GetModule("RadField")
    oRad.InsertFarFieldSphereSetup([
        "NAME:2D_Cuts", "UseCustomRadiationSurface:=", False,
        "CSDefinition:=", "Theta-Phi", "Polarization:=", "Linear",
        "ThetaStart:=", "-180deg", "ThetaStop:=", "180deg", "ThetaStep:=", "2deg",
        "PhiStart:=", "0deg", "PhiStop:=", "90deg", "PhiStep:=", "90deg", "UseLocalCS:=", False,
    ])
    oRad.InsertFarFieldSphereSetup([
        "NAME:Sphere_3D", "UseCustomRadiationSurface:=", False,
        "CSDefinition:=", "Theta-Phi", "Polarization:=", "Linear",
        "ThetaStart:=", "0deg", "ThetaStop:=", "180deg", "ThetaStep:=", "10deg",
        "PhiStart:=", "0deg", "PhiStop:=", "360deg", "PhiStep:=", "10deg", "UseLocalCS:=", False,
    ])

    oProject.SaveAs(PROJ_PATH, True)
    log_msg("SAVED project " + PROJ_PATH)

    if RUN_SIMULATION:
        t0 = time.time()
        log_msg("ANALYZE START Setup1")
        oDesign.AnalyzeAll()
        log_msg("ANALYZE DONE in {0:.1f} s".format(time.time() - t0))
        for suf, fn in [("conv", oDesign.ExportConvergence), ("profile", oDesign.ExportProfile), ("mesh", oDesign.ExportMeshStats)]:
            try:
                fn("Setup1", "", OUT_DIR + "/{0}.txt".format(suf))
            except Exception as exc:
                log_msg("WARN {0}: {1}".format(suf, exc))
        oProject.Save()

    oReport = oDesign.GetModule("ReportSetup")
    export_report(oReport, "S11_dB", "Modal Solution Data", "Rectangular Plot", "Setup1 : Sweep_S11",
                  ["Domain:=", "Sweep"], ["Freq:=", ["All"]],
                  ["X Component:=", "Freq", "Y Component:=", ["dB(S(1,1))"]])
    export_report(oReport, "Smith_S11", "Modal Solution Data", "Smith Chart", "Setup1 : Sweep_S11",
                  ["Domain:=", "Sweep"], ["Freq:=", ["All"]],
                  ["Polar Component:=", ["S(1,1)"]])
    export_report(oReport, "Zin_ReIm", "Modal Solution Data", "Rectangular Plot", "Setup1 : Sweep_S11",
                  ["Domain:=", "Sweep"], ["Freq:=", ["All"]],
                  ["X Component:=", "Freq", "Y Component:=", ["re(Z(1,1))", "im(Z(1,1))"]])

    for suf, sol in [("Low", "Setup1 : Sweep_FF_Low"), ("High", "Setup1 : Sweep_FF_High"), ("High2", "Setup1 : Sweep_FF_High2")]:
        export_report(oReport, "AntParams_" + suf, "Antenna Parameters", "Data Table", sol,
                      ["Context:=", "Sphere_3D"], ["Freq:=", ["All"]],
                      ["X Component:=", "Freq", "Y Component:=", ["RadiationEfficiency", "PeakDirectivity", "PeakGain", "PeakRealizedGain", "AcceptedPower", "RadiatedPower"]])
        export_report(oReport, "Bore_" + suf, "Far Fields", "Data Table", sol,
                      ["Context:=", "2D_Cuts"], ["Freq:=", ["All"], "Phi:=", ["0deg"], "Theta:=", ["0deg"]],
                      ["X Component:=", "Freq", "Y Component:=", ["dB(DirTotal)", "dB(GainTotal)", "dB(RealizedGainTotal)"]])

    export_report(oReport, "Pattern_Low", "Far Fields", "Radiation Pattern", "Setup1 : Sweep_FF_Low",
                  ["Context:=", "2D_Cuts"], ["Theta:=", ["All"], "Phi:=", ["0deg", "90deg"], "Freq:=", ["2.37GHz"]],
                  ["Ang Component:=", "Theta", "Mag Component:=", ["dB(GainTotal)", "dB(RealizedGainTotal)", "dB(RealizedGainPhi)", "dB(RealizedGainTheta)"]])
    export_report(oReport, "Pattern_High", "Far Fields", "Radiation Pattern", "Setup1 : Sweep_FF_High",
                  ["Context:=", "2D_Cuts"], ["Theta:=", ["All"], "Phi:=", ["0deg", "90deg"], "Freq:=", ["5.51GHz"]],
                  ["Ang Component:=", "Theta", "Mag Component:=", ["dB(GainTotal)", "dB(RealizedGainTotal)", "dB(RealizedGainPhi)", "dB(RealizedGainTheta)"]])
    export_report(oReport, "Pattern_High2", "Far Fields", "Radiation Pattern", "Setup1 : Sweep_FF_High2",
                  ["Context:=", "2D_Cuts"], ["Theta:=", ["All"], "Phi:=", ["0deg", "90deg"], "Freq:=", ["6.26GHz"]],
                  ["Ang Component:=", "Theta", "Mag Component:=", ["dB(GainTotal)", "dB(RealizedGainTotal)", "dB(RealizedGainPhi)", "dB(RealizedGainTheta)"]])
    export_report(oReport, "Gain3D_Low", "Far Fields", "Data Table", "Setup1 : Sweep_FF_Low",
                  ["Context:=", "Sphere_3D"], ["Freq:=", ["2.37GHz"], "Phi:=", ["All"], "Theta:=", ["All"]],
                  ["X Component:=", "Theta", "Y Component:=", ["dB(RealizedGainTotal)"]])
    export_report(oReport, "Gain3D_High", "Far Fields", "Data Table", "Setup1 : Sweep_FF_High",
                  ["Context:=", "Sphere_3D"], ["Freq:=", ["5.51GHz"], "Phi:=", ["All"], "Theta:=", ["All"]],
                  ["X Component:=", "Theta", "Y Component:=", ["dB(RealizedGainTotal)"]])

    oEditor.FitAll()
    oProject.Save()
    log_msg("ALL DONE ORIG")


try:
    main()
except Exception:
    log_msg("FATAL:\n" + traceback.format_exc())
    raise
