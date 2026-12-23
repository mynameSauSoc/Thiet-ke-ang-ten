# -*- coding: utf-8 -*-
"""Quick 2-point Discrete HFSS 2020 R1 run for Rogers RO4003C benchmark (RO_Lp262)
to obtain real RadiationEfficiency, PeakDirectivity, PeakGain, PeakRealizedGain
at 2.44 GHz and 5.84 GHz for quantitative comparison against FR-4 (Goi improved).
Strict IronPython 2.7, pure ASCII, low RAM (~1.0 GB)."""

import os
import time
import traceback
import ScriptEnv

WORK_DIR = "D:/HFSS_Sim/Mabaso2018/tune_suite"
PROJ_PATH = WORK_DIR + "/Mabaso2018_RO4003C_2pt.aedt"
OUT_DIR = WORK_DIR + "/results_ro4003c"
LOG_FILE = OUT_DIR + "/log.txt"
DESIGN_NAME = "RO4003C_Lp262_Bench"


def log_msg(txt):
    if not os.path.exists(OUT_DIR):
        os.makedirs(OUT_DIR)
    f = open(LOG_FILE, "a")
    f.write("[{0}] {1}\n".format(time.strftime("%H:%M:%S"), txt))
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


def ensure_mat(oDefMgr, name, er, tand):
    if not oDefMgr.DoesMaterialExist(name):
        oDefMgr.AddMaterial([
            "NAME:{0}".format(name), "CoordinateSystemType:=", "Cartesian",
            ["NAME:AttachedData"], ["NAME:ModifierData"],
            "permittivity:=", str(er), "conductivity:=", "0", "dielectric_loss_tangent:=", str(tand),
        ])


def main():
    if not os.path.exists(OUT_DIR):
        os.makedirs(OUT_DIR)
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)
    log_msg("START " + DESIGN_NAME)
    ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
    oDesktop.RestoreWindow()
    oProject = oDesktop.NewProject()
    oProject.InsertDesign("HFSS", DESIGN_NAME, "DrivenModal", "")
    oDesign = oProject.SetActiveDesign(DESIGN_NAME)
    oEditor = oDesign.SetActiveEditor("3D Modeler")
    oEditor.SetModelUnits(["NAME:Units Parameter", "Units:=", "mm", "Rescale:=", False])

    params = [
        ("Lg", "50mm"), ("Wg", "50mm"), ("H_sub", "1.524mm"),
        ("Lp", "26.2mm"), ("Wp", "26.2mm"),
        ("Xf", "-1mm"), ("Yf", "6.8mm"),
        ("R_in", "0.65mm"), ("R_out", "2.335mm"), ("L_coax", "5mm"), ("T_wall", "0.4mm"),
        ("L_slot", "20mm"), ("W_slot", "3mm"),
        ("X_slotA", "-19mm"), ("Y_slotA", "10mm"),
        ("X_slotB", "-10mm"), ("Y_slotB", "-6.5mm"),
        ("Ell_maj", "5mm"), ("Ell_min", "3mm"),
        ("X_slotC", "13.8mm"), ("Y_slotC", "0mm"),
        ("AirPad", "38mm"),
    ]
    new_props = ["NAME:NewProps"]
    for vn, vv in params:
        new_props.append(["NAME:{0}".format(vn), "PropType:=", "VariableProp", "UserDef:=", True, "Value:=", vv])
    oDesign.ChangeProperty(["NAME:AllTabs", ["NAME:LocalVariableTab", ["NAME:PropServers", "LocalVariables"], new_props]])

    oDefMgr = oProject.GetDefinitionManager()
    ensure_mat(oDefMgr, "RO4003C", 3.55, 0.0027)
    ensure_mat(oDefMgr, "PTFE_SMA", 2.1, 0.0002)

    oEditor.CreateBox(
        ["NAME:BoxParameters", "XPosition:=", "-Lg/2", "YPosition:=", "-Wg/2", "ZPosition:=", "0mm",
         "XSize:=", "Lg", "YSize:=", "Wg", "ZSize:=", "H_sub"],
        solid_attrs("Substrate", "RO4003C", "(220 200 160)", 0.45, True),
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
        solid_attrs("CoaxDielectric", "PTFE_SMA", "(235 235 245)", 0.35, True),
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
        "NAME:Setup1", "IsEnabled:=", True, "Frequency:=", "5.84GHz",
        "MaxDeltaS:=", 0.025, "MaximumPasses:=", 10, "MinimumPasses:=", 2,
        "MinimumConvergedPasses:=", 2, "PercentRefinement:=", 25, "BasisOrder:=", 1,
        "DoLambdaRefine:=", True, "DoMaterialLambda:=", True, "SetLambdaTarget:=", False,
        "Target:=", 0.3333, "UseMaxTetIncrease:=", False, "PortAccuracy:=", 2,
        "UseABCOnPort:=", False, "SetPortMinMaxTri:=", False, "UseDomains:=", False,
        "UseIterativeSolver:=", False, "SaveRadFieldsOnly:=", False, "SaveAnyFields:=", True,
    ])
    oAnalysis.InsertFrequencySweep("Setup1", [
        "NAME:Sweep_244", "IsEnabled:=", True, "RangeType:=", "SinglePoints",
        "RangeStart:=", "2.44GHz", "RangeEnd:=", "2.44GHz", "RangeStep:=", "0GHz",
        "Type:=", "Discrete", "SaveFields:=", True, "SaveRadFields:=", True, "ExtrapToDC:=", False,
    ])
    oAnalysis.InsertFrequencySweep("Setup1", [
        "NAME:Sweep_584", "IsEnabled:=", True, "RangeType:=", "SinglePoints",
        "RangeStart:=", "5.84GHz", "RangeEnd:=", "5.84GHz", "RangeStep:=", "0GHz",
        "Type:=", "Discrete", "SaveFields:=", True, "SaveRadFields:=", True, "ExtrapToDC:=", False,
    ])
    oRad = oDesign.GetModule("RadField")
    oRad.InsertFarFieldSphereSetup([
        "NAME:Sphere_3D", "UseCustomRadiationSurface:=", False,
        "CSDefinition:=", "Theta-Phi", "Polarization:=", "Linear",
        "ThetaStart:=", "0deg", "ThetaStop:=", "180deg", "ThetaStep:=", "10deg",
        "PhiStart:=", "0deg", "PhiStop:=", "360deg", "PhiStep:=", "10deg", "UseLocalCS:=", False,
    ])

    oProject.SaveAs(PROJ_PATH, True)
    t0 = time.time()
    oDesign.AnalyzeAll()
    log_msg("ANALYZE DONE in {0:.1f}s".format(time.time() - t0))
    for suf, fn in [("conv", oDesign.ExportConvergence), ("profile", oDesign.ExportProfile)]:
        try:
            fn("Setup1", "", OUT_DIR + "/{0}.txt".format(suf))
        except Exception as exc:
            log_msg("WARN {0}: {1}".format(suf, exc))

    oReport = oDesign.GetModule("ReportSetup")
    for tag, sol in [("244", "Setup1 : Sweep_244"), ("584", "Setup1 : Sweep_584")]:
        rn = "AntParams_RO_" + tag
        oReport.CreateReport(
            rn, "Antenna Parameters", "Data Table", sol,
            ["Context:=", "Sphere_3D"], ["Freq:=", ["All"]],
            ["X Component:=", "Freq", "Y Component:=", ["RadiationEfficiency", "PeakDirectivity", "PeakGain", "PeakRealizedGain", "AcceptedPower", "RadiatedPower"]], [],
        )
        oReport.ExportToFile(rn, (OUT_DIR + "/{0}.csv".format(rn)).replace("\\", "/"))
    oProject.Save()
    log_msg("ALL DONE RO4003C 2PT")


try:
    main()
except Exception:
    log_msg("FATAL:\n" + traceback.format_exc())
    raise
