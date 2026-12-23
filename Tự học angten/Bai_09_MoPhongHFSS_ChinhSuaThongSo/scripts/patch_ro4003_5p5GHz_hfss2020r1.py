# -*- coding: utf-8 -*-
"""
patch_ro4003_5p5GHz_hfss2020r1.py
Script IronPython 2.7 goc cho ANSYS Electronics Desktop / HFSS 2020 R1 (AnsysEM 20.1)
Mo hinh: Anten Microstrip Patch 5.5 GHz tren de Rogers RO4003C (Dk=3.55, tanD=0.0027, h=0.813 mm)
         Cap nguon: Coaxial Probe 50 ohm + Wave Port + De-embedding 4.0 mm (ve mat dat z=0)

HUONG DAN CHAY AN TOAN (TRONG THU MUC KHONG DAU TIENG VIET!):
  1. Copy file nay sang thu muc thuan ASCII, vi du: D:\HFSS_Sim\patch_ro4003_5p5GHz_hfss2020r1.py
  2. Mo ANSYS HFSS 2020 R1 -> menu Tools > Run Script... -> chon file nay.
  3. Giu RUN_SIMULATION = False de Visual Check 3D + HFSS > Validation Check xanh 100%.
  4. Chay Analyze All -> kiem tra S11, Smith Chart (da de-embed), Gain & Pattern.

LUU Y QUAN TRONG CHO HFSS 2020 R1:
  - KHONG dung pyaedt / ansys.aedt.core (khong tuong thich 2020 R1).
  - KHONG dung f-string, type hints, numpy, pathlib (IronPython 2.7).
  - KHONG dat ten bien HFSS 1 ky tu (R, h, c, e...) de tranh trung bien noi bo HFSS.
  - Chay batch: ansysedt.exe -iconic -logfile run.log -RunScriptAndExit script.py (KHONG dung -ng).
"""

import os
import traceback
import ScriptEnv

# ==============================================================================
# 1. CAU HINH CHUNG & THONG SO VAT LIEU / TAN SO
# ==============================================================================
DESIGN_NAME = "Patch_RO4003C_5p5GHz"
RUN_SIMULATION = False   # De False de kiem tra truc quan 3D truoc khi bam Analyze All
EXPORT_CSV = False       # Dat True neu muon tu dong xuat file CSV sau khi giai xong
OUT_DIR = "D:/HFSS_Sim/patch_5p5_results"

# Tan so (GHz)
F_SOL_GHZ = 6.0          # Dat Solution Freq o dau tren dai quet / >= tan so cao nhat
F_SWEEP_START = "4.5GHz"
F_SWEEP_END = "6.5GHz"
F_FF_START = "5.2GHz"
F_FF_END = "5.8GHz"
F_FF_STEP = "0.05GHz"
F_PAT_GHZ = "5.5GHz"

# Vat lieu de Rogers RO4003C (Design Dk = 3.55 @ 10 GHz, tanD = 0.0027)
SUB_NAME = "RO4003C_Design"
SUB_ER = "3.55"
SUB_TAND = "0.0027"

# Gia tri so thuc de tinh IntLine cua Wave Port (HFSS 2020 R1 yeu cau so thuc + don vi)
X_PROBE_NUM = 2.10       # Tu tam patch doc truc X (L/2 - y0 = 7.11 - 5.01 = 2.10 mm)
R_INNER_NUM = 0.45       # Ban kinh loi dong cap dong truc 50 ohm PTFE (mm)
R_OUTER_NUM = 1.50       # Ban kinh ngoai lop dien moi PTFE (Z0 = 60/sqrt(2.1)*ln(1.5/0.45) = 49.8 ohm)
L_COAX_NUM = 4.00        # Chieu dai doan cap dong truc duoi GND (De-embed dung bang gia tri nay!)

# Danh sach bien cuc bo HFSS (moi ten >= 2 ky tu, KHONG trung bien noi bo R, h, c, e)
PARAMS = [
    ("W_patch", "18.07mm"),    # Tinh tu rf_toolkit.patch_design(5.5, 3.55, 0.813)
    ("L_patch", "14.22mm"),    # Quyet dinh truc tiep tan so cong huong f0 = 5.5 GHz
    ("W_sub", "44.0mm"),       # Be rong de & GND (> W_patch + 6*h + 20 mm)
    ("L_sub", "40.0mm"),       # Chieu dai de & GND (> L_patch + 6*h + 20 mm)
    ("H_sub", "0.813mm"),      # Do day chuan Rogers RO4003C (32 mil)
    ("X_probe", "{0}mm".format(X_PROBE_NUM)),  # Dich X_probe de chinh Rin ve 50 ohm!
    ("R_inner", "{0}mm".format(R_INNER_NUM)),
    ("R_outer", "{0}mm".format(R_OUTER_NUM)),
    ("L_coax", "{0}mm".format(L_COAX_NUM)),
    ("Cap_thick", "0.5mm"),    # Nap PEC chan mat sau Wave Port ben trong AirBox
    ("AirPad", "18.0mm"),      # >= lambda0/4 @ 4.5 GHz (66.6/4 = 16.7 mm -> chon 18 mm)
]


def _make_box(oEditor, name, xpos, ypos, zpos, xsize, ysize, zsize, color, transp, material, solve_inside):
    oEditor.CreateBox(
        [
            "NAME:BoxParameters",
            "XPosition:=", xpos, "YPosition:=", ypos, "ZPosition:=", zpos,
            "XSize:=", xsize, "YSize:=", ysize, "ZSize:=", zsize,
        ],
        [
            "NAME:Attributes",
            "Name:=", name, "Flags:=", "", "Color:=", color,
            "Transparency:=", transp, "PartCoordinateSystem:=", "Global", "UDMId:=", "",
            "MaterialValue:=", "\"{0}\"".format(material),
            "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", solve_inside,
            "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False,
            "IsLightweight:=", False,
        ]
    )


def _make_rect_z(oEditor, name, xstart, ystart, zstart, width, height, color, transp):
    oEditor.CreateRectangle(
        [
            "NAME:RectangleParameters",
            "IsCovered:=", True,
            "XStart:=", xstart, "YStart:=", ystart, "ZStart:=", zstart,
            "Width:=", width, "Height:=", height, "WhichAxis:=", "Z",
        ],
        [
            "NAME:Attributes",
            "Name:=", name, "Flags:=", "", "Color:=", color,
            "Transparency:=", transp, "PartCoordinateSystem:=", "Global", "UDMId:=", "",
            "MaterialValue:=", "\"vacuum\"",
            "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", True,
            "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False,
            "IsLightweight:=", False,
        ]
    )


def _make_cyl_z(oEditor, name, xc, yc, zc, radius, height, color, transp, material, solve_inside):
    oEditor.CreateCylinder(
        [
            "NAME:CylinderParameters",
            "XCenter:=", xc, "YCenter:=", yc, "ZCenter:=", zc,
            "Radius:=", radius, "Height:=", height,
            "WhichAxis:=", "Z", "NumSides:=", "0",
        ],
        [
            "NAME:Attributes",
            "Name:=", name, "Flags:=", "", "Color:=", color,
            "Transparency:=", transp, "PartCoordinateSystem:=", "Global", "UDMId:=", "",
            "MaterialValue:=", "\"{0}\"".format(material),
            "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", solve_inside,
            "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False,
            "IsLightweight:=", False,
        ]
    )


def _make_circle_z(oEditor, name, xc, yc, zc, radius, color, transp):
    oEditor.CreateCircle(
        [
            "NAME:CircleParameters",
            "IsCovered:=", True,
            "XCenter:=", xc, "YCenter:=", yc, "ZCenter:=", zc,
            "Radius:=", radius, "WhichAxis:=", "Z", "NumSegments:=", "0",
        ],
        [
            "NAME:Attributes",
            "Name:=", name, "Flags:=", "", "Color:=", color,
            "Transparency:=", transp, "PartCoordinateSystem:=", "Global", "UDMId:=", "",
            "MaterialValue:=", "\"vacuum\"",
            "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", True,
            "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False,
            "IsLightweight:=", False,
        ]
    )


def main():
    # 2. KHOI TAO DU AN HFSS 2020 R1
    ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
    oDesktop.RestoreWindow()
    oProject = oDesktop.NewProject()
    oProject.InsertDesign("HFSS", DESIGN_NAME, "DrivenModal", "")
    oDesign = oProject.SetActiveDesign(DESIGN_NAME)
    oEditor = oDesign.SetActiveEditor("3D Modeler")
    oEditor.SetModelUnits(["NAME:Units Parameter", "Units:=", "mm", "Rescale:=", False])

    # 3. KHAI BAO BIEN CUC BO
    new_props = ["NAME:NewProps"]
    for var_name, var_val in PARAMS:
        new_props.append([
            "NAME:{0}".format(var_name),
            "PropType:=", "VariableProp",
            "UserDef:=", True,
            "Value:=", var_val,
        ])
    oDesign.ChangeProperty([
        "NAME:AllTabs",
        ["NAME:LocalVariableTab", ["NAME:PropServers", "LocalVariables"], new_props]
    ])

    # 4. KHAI BAO VAT LIEU RO4003C & PTFE (neu chua co)
    oDefMgr = oProject.GetDefinitionManager()
    if not oDefMgr.DoesMaterialExist(SUB_NAME):
        oDefMgr.AddMaterial([
            "NAME:{0}".format(SUB_NAME),
            "CoordinateSystemType:=", "Cartesian",
            ["NAME:AttachedData"],
            ["NAME:ModifierData"],
            "permittivity:=", SUB_ER,
            "conductivity:=", "0",
            "dielectric_loss_tangent:=", SUB_TAND,
        ])
    ptfe_name = "Coax_PTFE_2p1"
    if not oDefMgr.DoesMaterialExist(ptfe_name):
        oDefMgr.AddMaterial([
            "NAME:{0}".format(ptfe_name),
            "CoordinateSystemType:=", "Cartesian",
            ["NAME:AttachedData"],
            ["NAME:ModifierData"],
            "permittivity:=", "2.1",
            "conductivity:=", "0",
            "dielectric_loss_tangent:=", "0.0002",
        ])

    # 5. DUNG MO HINH 3D THAM SO HOA
    # 5a. De dien moi Rogers RO4003C (tam tai X=0, Y=0; Z tu 0 -> H_sub)
    _make_box(oEditor, "Substrate",
              "-L_sub/2", "-W_sub/2", "0mm",
              "L_sub", "W_sub", "H_sub",
              "(190 175 130)", 0.40, SUB_NAME, True)

    # 5b. Mat phang dat Ground (Z = 0) va khoet lo thoat cho cap dong truc
    _make_rect_z(oEditor, "Ground",
                 "-L_sub/2", "-W_sub/2", "0mm",
                 "L_sub", "W_sub", "(150 150 150)", 0.25)
    _make_circle_z(oEditor, "Gnd_Hole", "X_probe", "0mm", "0mm", "R_outer", "(255 0 0)", 0.0)
    oEditor.Subtract(
        ["NAME:Selections", "Blank Parts:=", "Ground", "Tool Parts:=", "Gnd_Hole"],
        ["NAME:SubtractParameters", "KeepOriginals:=", False]
    )

    # 5c. Tam buc xa Top_Patch (Z = H_sub; L_patch doc truc X -> dieu chinh f0!)
    _make_rect_z(oEditor, "Top_Patch",
                 "-L_patch/2", "-W_patch/2", "H_sub",
                 "L_patch", "W_patch", "(235 160 40)", 0.15)

    # 5d. Cap dong truc 50 ohm duoi GND (Z tu -L_coax -> 0) + loi Probe xuyen len Patch (Z=H_sub)
    _make_cyl_z(oEditor, "Coax_Dielectric",
                "X_probe", "0mm", "-L_coax", "R_outer", "L_coax",
                "(210 230 255)", 0.45, ptfe_name, True)
    _make_cyl_z(oEditor, "Coax_Inner_Pin",
                "X_probe", "0mm", "-L_coax", "R_inner", "L_coax + H_sub",
                "(220 120 30)", 0.0, "pec", False)
    # Tao vo boc mass (Outer Shield) mong xung quanh PTFE va nap PEC chan mat sau Wave Port
    _make_cyl_z(oEditor, "Coax_Shield",
                "X_probe", "0mm", "-L_coax", "R_outer + 0.3mm", "L_coax",
                "(120 120 120)", 0.35, "pec", False)
    _make_cyl_z(oEditor, "Coax_Shield_Cut",
                "X_probe", "0mm", "-L_coax", "R_outer", "L_coax",
                "(255 0 0)", 0.0, "vacuum", True)
    oEditor.Subtract(
        ["NAME:Selections", "Blank Parts:=", "Coax_Shield", "Tool Parts:=", "Coax_Shield_Cut"],
        ["NAME:SubtractParameters", "KeepOriginals:=", False]
    )
    # Nap PEC mong chan sau Wave Port (bat buoc khi dat Wave Port ben trong AirBox!)
    _make_cyl_z(oEditor, "Coax_Port_Cap",
                "X_probe", "0mm", "-L_coax - Cap_thick", "R_outer + 0.3mm", "Cap_thick",
                "(90 90 90)", 0.15, "pec", False)

    # Tam 2D Port_Coax ngay tai Z = -L_coax (noi giao giua cap PTFE va nap PEC)
    _make_circle_z(oEditor, "Port_Coax",
                   "X_probe", "0mm", "-L_coax", "R_outer", "(255 50 50)", 0.1)

    # 5e. Hop buc xa AirBox (dem >= lambda0/4 tai f_sweep_start = 4.5 GHz -> 18 mm)
    _make_box(oEditor, "AirBox",
              "-L_sub/2 - AirPad", "-W_sub/2 - AirPad", "-L_coax - Cap_thick - AirPad",
              "L_sub + 2*AirPad", "W_sub + 2*AirPad", "L_coax + Cap_thick + H_sub + 2*AirPad",
              "(120 180 255)", 0.93, "vacuum", True)

    # 6. RANH GIOI, WAVE PORT (DE-EMBED) & EP LUOI CUC BO AN TOAN CHO 8 GB RAM
    oBoundary = oDesign.GetModule("BoundarySetup")
    oBoundary.AssignPerfectE([
        "NAME:PerfE_Metals",
        "Objects:=", ["Ground", "Top_Patch"],
        "InfGroundPlane:=", False,
    ])
    oBoundary.AssignRadiation([
        "NAME:Rad1",
        "Objects:=", ["AirBox"],
        "IsFssReference:=", False,
        "IsForPML:=", False,
    ])

    # Wave Port co De-embedding = 4.0 mm de dua mat chuan pha len ngay z = 0 (chan anten)
    int_start_x = "{0}mm".format(X_PROBE_NUM + R_OUTER_NUM)
    int_end_x = "{0}mm".format(X_PROBE_NUM + R_INNER_NUM)
    int_z = "{0}mm".format(-L_COAX_NUM)
    oBoundary.AssignWavePort([
        "NAME:P1_Wave",
        "Objects:=", ["Port_Coax"],
        "NumModes:=", 1,
        "UseLineModeAlignment:=", False,
        "DoDeembed:=", True,
        "DeembedDist:=", "{0}mm".format(L_COAX_NUM),
        "RenormalizeAllTerminals:=", True,
        [
            "NAME:Modes",
            [
                "NAME:Mode1",
                "ModeNum:=", 1,
                "UseIntLine:=", True,
                [
                    "NAME:IntLine",
                    "Coordinate System:=", "Global",
                    "Start:=", [int_start_x, "0mm", int_z],
                    "End:=", [int_end_x, "0mm", int_z],
                ],
                "AlignmentGroup:=", 0,
                "CharImp:=", "Zpi",
                "RenormImp:=", "50ohm",
            ],
        ],
        "ShowReporterFilter:=", False,
        "ReporterFilter:=", [True],
        "UseAnalyticAlignment:=", False,
    ])

    # Ep luoi vua du (1.5 mm tren Top_Patch) -> nhe RAM (< 1.5 GB tren laptop 8 GB!)
    oMesh = oDesign.GetModule("MeshSetup")
    oMesh.AssignLengthOp([
        "NAME:Patch_Mesh",
        "RefineInside:=", False,
        "Objects:=", ["Top_Patch"],
        "RestrictLength:=", True,
        "MaxLength:=", "1.5mm",
    ])

    # 7. SOLUTION SETUP (Tai f_sol = 6.0 GHz) & SWEEPS
    oAnalysis = oDesign.GetModule("AnalysisSetup")
    oAnalysis.InsertSetup("HfssDriven", [
        "NAME:Setup1",
        "IsEnabled:=", True,
        "Frequency:=", "{0}GHz".format(F_SOL_GHZ),
        "MaxDeltaS:=", 0.02,
        "MaximumPasses:=", 15,
        "MinimumPasses:=", 2,
        "MinimumConvergedPasses:=", 2,
        "PercentRefinement:=", 25,
        "BasisOrder:=", 1,
        "DoLambdaRefine:=", True,
        "DoMaterialLambda:=", True,
        "SetLambdaTarget:=", False,
        "Target:=", 0.3333,
        "UseMaxTetIncrease:=", False,
        "PortAccuracy:=", 2,
        "UseABCOnPort:=", False,
        "SetPortMinMaxTri:=", False,
        "UseDomains:=", False,
        "UseIterativeSolver:=", False,
        "SaveRadFieldsOnly:=", False,
        "SaveAnyFields:=", True,
    ])

    # Interpolating cho duong cong S11 min (nhanh)
    oAnalysis.InsertFrequencySweep("Setup1", [
        "NAME:Sweep_S11",
        "IsEnabled:=", True,
        "RangeType:=", "LinearStep",
        "RangeStart:=", F_SWEEP_START,
        "RangeEnd:=", F_SWEEP_END,
        "RangeStep:=", "0.01GHz",
        "Type:=", "Interpolating",
        "SaveFields:=", False,
        "SaveRadFields:=", False,
        "InterpTolerance:=", 0.5,
        "InterpMaxSolns:=", 250,
        "InterpMinSolns:=", 0,
        "InterpMinSubranges:=", 1,
        "ExtrapToDC:=", False,
    ])

    # Discrete luu truong xa de ve Gain(f) & Pattern dung tan so
    oAnalysis.InsertFrequencySweep("Setup1", [
        "NAME:Sweep_FF",
        "IsEnabled:=", True,
        "RangeType:=", "LinearStep",
        "RangeStart:=", F_FF_START,
        "RangeEnd:=", F_FF_END,
        "RangeStep:=", F_FF_STEP,
        "Type:=", "Discrete",
        "SaveFields:=", True,
        "SaveRadFields:=", True,
        "ExtrapToDC:=", False,
    ])

    # 8. FAR FIELD SPHERE & TAO SAN DO THI NGHIEM THU
    oRad = oDesign.GetModule("RadField")
    oRad.InsertFarFieldSphereSetup([
        "NAME:2D_Cuts",
        "UseCustomRadiationSurface:=", False,
        "CSDefinition:=", "Theta-Phi",
        "Polarization:=", "Linear",
        "ThetaStart:=", "-180deg", "ThetaStop:=", "180deg", "ThetaStep:=", "2deg",
        "PhiStart:=", "0deg", "PhiStop:=", "90deg", "PhiStep:=", "90deg",
        "UseLocalCS:=", False,
    ])

    if RUN_SIMULATION:
        oProject.Save()
        oDesign.AnalyzeAll()

    oReport = oDesign.GetModule("ReportSetup")
    reports = [
        ("S11_dB", "Modal Solution Data", "Rectangular Plot", "Setup1 : Sweep_S11",
         ["Domain:=", "Sweep"], ["Freq:=", ["All"]],
         ["X Component:=", "Freq", "Y Component:=", ["dB(S(1,1))"]]),
        ("Zin_Smith_Deembed", "Modal Solution Data", "Smith Chart", "Setup1 : Sweep_S11",
         ["Domain:=", "Sweep"], ["Freq:=", ["All"]],
         ["Polar Component:=", ["S(1,1)"]]),
        ("Gain_vs_Freq", "Far Fields", "Rectangular Plot", "Setup1 : Sweep_FF",
         ["Context:=", "2D_Cuts"], ["Freq:=", ["All"], "Phi:=", ["0deg"], "Theta:=", ["0deg"]],
         ["X Component:=", "Freq", "Y Component:=", ["dB(RealizedGainTotal)", "dB(GainTotal)"]]),
        ("Pattern_5p5GHz", "Far Fields", "Radiation Pattern", "Setup1 : Sweep_FF",
         ["Context:=", "2D_Cuts"], ["Theta:=", ["All"], "Phi:=", ["0deg", "90deg"], "Freq:=", [F_PAT_GHZ]],
         ["Ang Component:=", "Theta", "Mag Component:=", ["dB(RealizedGainTotal)"]]),
    ]

    if EXPORT_CSV and not os.path.exists(OUT_DIR):
        os.makedirs(OUT_DIR)
    for r_name, r_type, d_type, sol, ctx, fam, comp in reports:
        try:
            oReport.CreateReport(r_name, r_type, d_type, sol, ctx, fam, comp, [])
            if RUN_SIMULATION and EXPORT_CSV:
                oReport.ExportToFile(r_name, os.path.join(OUT_DIR, "{0}.csv".format(r_name)).replace("\\", "/"))
        except Exception as exc:
            oDesktop.AddMessage("", "", 1, "Warning creating report {0}: {1}".format(r_name, exc))

    oEditor.FitAll()
    oDesktop.AddMessage("", "", 0, "SUCCESS: Built RO4003C 5.5 GHz Coax-Fed Patch! Check Validation then Analyze All.")


try:
    main()
except Exception:
    try:
        oDesktop.AddMessage("", "", 2, traceback.format_exc())
    except Exception:
        pass
    raise
