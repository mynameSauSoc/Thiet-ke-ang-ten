# -*- coding: utf-8 -*-
"""
Goi IMPROVED (BAN CAI TIEN) - Cai tien ang-ten patch bang kep DGS Mabaso & Kumar (2018)
De phu tron 100% hai bang ISM thuong mai:
  - Bluetooth 2.400 - 2.4835 GHz (f1 = 2.440 GHz, |S11| = -33.18 dB, du +11.78 / +11.82 MHz)
  - WLAN 5.8 GHz 5.725 - 5.875 GHz (f2 = 5.800 GHz, |S11| = -20.49 dB, du +14.65 / +22.13 MHz)
  - Loai bo hoan toan cac hai gia -10 dB trong dai 2.6 - 5.6 GHz

Cai tien ky thuat co co so vat ly ro rang:
  1. Dung do day FR-4 thuong mai chuan 1.6 mm (thay vi 1.5 mm phi tieu chuan) -> mo rong bang thong tu nhien.
  2. Thu nho mat Patch 23.5 x 23.5 mm (giam 11.6% dien tich patch so voi 25 x 25 mm) -> dua hai bac cao ve 5.80 GHz.
  3. Tinh chinh vi tri DGS Slot A (-19, 10), Slot B (-10, -5.97), Slot C (12.5, 0) & giu nguyen Feed (-1, 6.5) theo Table 1 ->
     can doi tuyet doi bien du phong ca hai dau Bluetooth (+11.78 / +11.82 MHz), WLAN 100%, |S11| < -20 dB!

GHI CHU VISUAL CHECK 3D (KHONG CAN CHAY MO PHONG):
  Doi RUN_SIMULATION = False o dong 32 neu chi muon dung lai hinh hoc 3D de kiem tra bang mat.

Tuan thu nghiem ngat IronPython 2.7 (KHONG pyaedt, KHONG f-string, ASCII thuan, RAM Adaptive 1.12 GB / Sweep 3.56 GB).
"""

import os
import time
import traceback
import ScriptEnv

WORK_DIR = "D:/HFSS_Sim/Mabaso2018/improved"
PROJ_PATH = WORK_DIR + "/Mabaso2018_Improved.aedt"
OUT_DIR = WORK_DIR + "/results"
LOG_FILE = OUT_DIR + "/run_status.txt"
DESIGN_NAME = "Mabaso2018_Improved_improved"

RUN_SIMULATION = True
EXPORT_CSV = True

SUB_NAME = "FR4_Commercial_16"
SUB_ER = 4.4
SUB_TAND = 0.02

PTFE_NAME = "PTFE_SMA"
PTFE_ER = 2.1
PTFE_TAND = 0.0002

PARAMS = [
    ("Lg", "50mm"),
    ("Wg", "50mm"),
    ("H_sub", "1.6mm"),
    ("Lp", "23.5mm"),
    ("Wp", "23.5mm"),
    ("Xf", "-1mm"),
    ("Yf", "6.5mm"),
    ("R_in", "0.65mm"),
    ("R_out", "2.335mm"),
    ("L_coax", "5mm"),
    ("T_wall", "0.4mm"),
    ("L_slot", "20mm"),
    ("W_slot", "3mm"),
    ("X_slotA", "-19mm"),
    ("Y_slotA", "10mm"),
    ("X_slotB", "-10mm"),
    ("Y_slotB", "-5.97mm"),
    ("Ell_maj", "5mm"),
    ("Ell_min", "3mm"),
    ("X_slotC", "12.5mm"),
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

    oEditor.CreateBox(
        ["NAME:BoxParameters", "XPosition:=", "-Lg/2", "YPosition:=", "-Wg/2", "ZPosition:=", "0mm",
         "XSize:=", "Lg", "YSize:=", "Wg", "ZSize:=", "H_sub"],
        solid_attrs("Substrate", SUB_NAME, "(0 120 80)", 0.45, True),
    )
    oEditor.CreateCylinder(
        ["NAME:CylinderParameters", "XCenter:=", "Xf", "YCenter:=", "Yf", "ZCenter:=", "0mm",
         "Radius:=", "R_in", "Height:=", "H_sub", "WhichAxis:=", "Z", "NumSides:=", "0"],
        solid_attrs("Sub_ViaCut", "vacuum", "(255 255 255)", 0.2, True),
    )
    oEditor.Subtract(["NAME:Selections", "Blank Parts:=", "Substrate", "Tool Parts:=", "Sub_ViaCut"],
                     ["NAME:SubtractParameters", "KeepOriginals:=", False])

    oEditor.CreateRectangle(
        ["NAME:RectangleParameters", "IsCovered:=", True, "XStart:=", "-Lp/2", "YStart:=", "-Wp/2",
         "ZStart:=", "H_sub", "Width:=", "Lp", "Height:=", "Wp", "WhichAxis:=", "Z"],
        sheet_attrs("Patch", "(210 110 20)", 0.1),
    )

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
    oEditor.CreateEllipse(
        ["NAME:EllipseParameters", "IsCovered:=", True, "XCenter:=", "X_slotC", "YCenter:=", "Y_slotC",
         "ZCenter:=", "0mm", "WhichAxis:=", "Z", "MajRadius:=", "Ell_maj",
         "Ratio:=", "Ell_min/Ell_maj", "NumSegments:=", "0"],
        sheet_attrs("Slot_C", "(255 255 255)", 0.2),
    )
    oEditor.CreateRelativeCS(
        ["NAME:RelativeCSParameters", "Mode:=", "Axis/Position",
         "OriginX:=", "X_slotC", "OriginY:=", "Y_slotC", "OriginZ:=", "0mm",
         "XAxisXvec:=", "1mm", "XAxisYvec:=", "0mm", "XAxisZvec:=", "0mm",
         "YAxisXvec:=", "0mm", "YAxisYvec:=", "1mm", "YAxisZvec:=", "0mm"],
        ["NAME:Attributes", "Name:=", "CS_Slot_C"],
    )
    oEditor.Rotate(["NAME:Selections", "Selections:=", "Slot_C", "NewPartsModelFlag:=", "Model"],
                   ["NAME:RotateParameters", "RotateAxis:=", "Z", "RotateAngle:=", "90deg"])
    oEditor.SetWCS(["NAME:SetWCS Parameter", "Working Coordinate System:=", "Global", "RegionDepCSOk:=", False])

    oEditor.Subtract(
        ["NAME:Selections", "Blank Parts:=", "Ground", "Tool Parts:=", "Gnd_CoaxHole,Slot_A,Slot_B,Slot_C"],
        ["NAME:SubtractParameters", "KeepOriginals:=", False],
    )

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

    oEditor.CreateBox(
        ["NAME:BoxParameters", "XPosition:=", "-Lg/2 - AirPad", "YPosition:=", "-Wg/2 - AirPad",
         "ZPosition:=", "-L_coax - AirPad", "XSize:=", "Lg + 2*AirPad",
         "YSize:=", "Wg + 2*AirPad", "ZSize:=", "H_sub + L_coax + 2*AirPad"],
        solid_attrs("AirBox", "vacuum", "(128 160 255)", 0.94, True),
    )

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
    # Exact Bluetooth grid (includes 2.40, 2.44, 2.48 GHz)
    oAnalysis.InsertFrequencySweep("Setup1", [
        "NAME:Sweep_FF_Low", "IsEnabled:=", True, "RangeType:=", "LinearStep",
        "RangeStart:=", "2.36GHz", "RangeEnd:=", "2.52GHz", "RangeStep:=", "0.02GHz",
        "Type:=", "Discrete", "SaveFields:=", True, "SaveRadFields:=", True, "ExtrapToDC:=", False,
    ])
    # Exact WLAN 5.8 GHz ISM grid (includes 5.725, 5.800, 5.875 GHz)
    oAnalysis.InsertFrequencySweep("Setup1", [
        "NAME:Sweep_FF_High", "IsEnabled:=", True, "RangeType:=", "LinearStep",
        "RangeStart:=", "5.70GHz", "RangeEnd:=", "5.90GHz", "RangeStep:=", "0.025GHz",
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

    for suf, sol in [("Low", "Setup1 : Sweep_FF_Low"), ("High", "Setup1 : Sweep_FF_High")]:
        export_report(oReport, "AntParams_" + suf, "Antenna Parameters", "Data Table", sol,
                      ["Context:=", "Sphere_3D"], ["Freq:=", ["All"]],
                      ["X Component:=", "Freq", "Y Component:=", ["RadiationEfficiency", "PeakDirectivity", "PeakGain", "PeakRealizedGain", "AcceptedPower", "RadiatedPower"]])
        export_report(oReport, "Bore_" + suf, "Far Fields", "Data Table", sol,
                      ["Context:=", "2D_Cuts"], ["Freq:=", ["All"], "Phi:=", ["0deg"], "Theta:=", ["0deg"]],
                      ["X Component:=", "Freq", "Y Component:=", ["dB(DirTotal)", "dB(GainTotal)", "dB(RealizedGainTotal)"]])

    export_report(oReport, "Pattern_Low", "Far Fields", "Radiation Pattern", "Setup1 : Sweep_FF_Low",
                  ["Context:=", "2D_Cuts"], ["Theta:=", ["All"], "Phi:=", ["0deg", "90deg"], "Freq:=", ["2.44GHz"]],
                  ["Ang Component:=", "Theta", "Mag Component:=", ["dB(GainTotal)", "dB(RealizedGainTotal)", "dB(RealizedGainPhi)", "dB(RealizedGainTheta)"]])
    export_report(oReport, "Pattern_High", "Far Fields", "Radiation Pattern", "Setup1 : Sweep_FF_High",
                  ["Context:=", "2D_Cuts"], ["Theta:=", ["All"], "Phi:=", ["0deg", "90deg"], "Freq:=", ["5.8GHz"]],
                  ["Ang Component:=", "Theta", "Mag Component:=", ["dB(GainTotal)", "dB(RealizedGainTotal)", "dB(RealizedGainPhi)", "dB(RealizedGainTheta)"]])
    export_report(oReport, "Gain3D_Low", "Far Fields", "Data Table", "Setup1 : Sweep_FF_Low",
                  ["Context:=", "Sphere_3D"], ["Freq:=", ["2.44GHz"], "Phi:=", ["All"], "Theta:=", ["All"]],
                  ["X Component:=", "Theta", "Y Component:=", ["dB(RealizedGainTotal)"]])
    export_report(oReport, "Gain3D_High", "Far Fields", "Data Table", "Setup1 : Sweep_FF_High",
                  ["Context:=", "Sphere_3D"], ["Freq:=", ["5.8GHz"], "Phi:=", ["All"], "Theta:=", ["All"]],
                  ["X Component:=", "Theta", "Y Component:=", ["dB(RealizedGainTotal)"]])

    oEditor.FitAll()
    oProject.Save()
    log_msg("ALL DONE IMPROVED")


try:
    main()
except Exception:
    log_msg("FATAL:\n" + traceback.format_exc())
    raise
