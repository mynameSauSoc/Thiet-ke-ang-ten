# -*- coding: utf-8 -*-
"""
Script IronPython 2.7 goc cho ANSYS Electronics Desktop / HFSS 2020 R1 (AnsysEM 20.1)
Bai bao: W. Liang et al., "A Dual-Band Circularly Polarized Complementary Antenna",
         IEEE Antennas and Wireless Propagation Letters (AWPL), Vol. 14, pp. 1153-1156, 2015.

Cach chay trong HFSS 2020 R1:
  Menu Tools > Run Script... -> chon file nay.
  Mac dinh RUN_SIMULATION = False de ban Visual Check 3D truoc khi bam Analyze All.
TUYET DOI KHONG dung pyaedt, KHONG dung f-string (tuong thich 100% IronPython 2.7).
"""

import ScriptEnv

# ==============================================================================
# 1. THONG SO DAU VAO (Da tham dinh & gan nhan nguon tu antenna-paper-mentor)
# ==============================================================================
DESIGN_NAME = "Liang2015_DualBand_CP"
RUN_SIMULATION = False  # De False de Visual Check 3D truoc khi bam Analyze All

# Tan so (GHz)
F_LOW_CP_GHZ = 2.41      # [P tr.1, Abstract] tam ARBW bang thap (RHCP)
F_HIGH_CP_GHZ = 5.38     # [P tr.1, Abstract] tam ARBW bang cao (LHCP)
F_HIGH_IM_GHZ = 5.8      # [P tr.1, Abstract] tam IMBW bang cao
F_SWEEP_START = "2.0GHz"
F_SWEEP_END = "7.0GHz"
F_FF_START = "2.0GHz"
F_FF_END = "6.2GHz"
F_STEP_DISCRETE = "0.05GHz"  # Dung cho Far-Field AR & RealizedGain theo tan so

# Vat lieu de FR-4 [P tr.1, Sec. II]
SUB_NAME = "FR4_Liang2015"
SUB_ER = "4.4"
SUB_TAND = "0.02"

# Bien kich thuoc tham so hoa (don vi mm)
# He toa do:
#   X: chieu ngang [-Ws/2 .. +Ws/2] (-15mm .. +15mm)
#   Y: chieu doc   [0 .. Ls]        (0mm .. 42mm), canh day feed o Y = 0
#   Z: do day de   [0 .. h]         (0mm = Ground mat duoi, 0.8mm = Top_Patch mat tren)
PARAMS = [
    ("Ws", "30mm"),          # [P tr.1, Sec. II] chieu rong de FR-4
    ("Ls", "42mm"),          # [P tr.1, Sec. II] chieu dai de FR-4
    ("h", "0.8mm"),          # [P tr.1, Sec. II] do day de FR-4
    ("R", "12mm"),           # [P tr.2, Fig. 1(a)] ban kinh ban nguyet
    ("H_gnd_L", "12mm"),     # [P tr.2, Fig. 1(a)] tu day len mep duoi khe trai
    ("H_gnd_R", "13mm"),     # [P tr.2, Fig. 1(a)] tu day len mep duoi khe chu L phai
    ("s_gap", "1mm"),        # [P tr.2, Fig. 1(a)] be rong khe hep
    ("H_base", "14mm"),      # [TINH] H_gnd_L + 2*s_gap = H_gnd_R + s_gap = 14mm (day hinh tron)
    ("Yc", "26mm"),          # [TINH] H_base + R = 26mm (toa do Y tam ban nguyet)
    ("Wf", "1.53mm"),        # [SUY LUAN / TINH] be rong duong vi dai 50 ohm (antenna_calc ms50)
    ("W_stub", "3mm"),       # [P tr.2, Fig. 1(a)] chieu dai mau/khe chu nhat (12 + 3 = 15mm)
    ("L2", "1mm"),           # [P tr.3, Sec. III-B] be rong mau/khe chu nhat (tham so quet)
    ("W_slot_L", "12.85mm"), # [P tr.2, Fig. 1(a)] chieu dai khe ngang ben trai
    ("W1", "13.85mm"),       # [P tr.3, Sec. III-A] chieu dai khe chu L ben phai (tham so quet)
    ("AirPad", "45mm"),      # [SUY LUAN / TINH] >= lambda0/4 @ 2.0GHz (37.5mm) cho buc xa 2 chieu
]


def rect_attrs(name, color, transparency):
    return [
        "NAME:Attributes",
        "Name:=", name,
        "Flags:=", "",
        "Color:=", color,
        "Transparency:=", transparency,
        "PartCoordinateSystem:=", "Global",
        "UDMId:=", "",
        "MaterialValue:=", "\"vacuum\"",
        "SurfaceMaterialValue:=", "\"\"",
        "SolveInside:=", True,
        "IsMaterialEditable:=", True,
        "UseMaterialAppearance:=", False,
        "IsLightweight:=", False,
    ]


def create_rect_z(oEditor, name, x0, y0, z0, w, ht, color="(255 128 65)", transp=0.2):
    oEditor.CreateRectangle(
        [
            "NAME:RectangleParameters",
            "IsCovered:=", True,
            "XStart:=", x0,
            "YStart:=", y0,
            "ZStart:=", z0,
            "Width:=", w,
            "Height:=", ht,
            "WhichAxis:=", "Z",
        ],
        rect_attrs(name, color, transp),
    )


def create_circle_z(oEditor, name, xc, yc, zc, rad, color="(255 128 65)", transp=0.2):
    oEditor.CreateCircle(
        [
            "NAME:CircleParameters",
            "IsCovered:=", True,
            "XCenter:=", xc,
            "YCenter:=", yc,
            "ZCenter:=", zc,
            "Radius:=", rad,
            "WhichAxis:=", "Z",
            "NumSegments:=", "0",
        ],
        rect_attrs(name, color, transp),
    )


# ==============================================================================
# 2. KHOI TAO HFSS 2020 R1
# ==============================================================================
ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
oDesktop.RestoreWindow()
oProject = oDesktop.NewProject()
oProject.InsertDesign("HFSS", DESIGN_NAME, "DrivenModal", "")
oDesign = oProject.SetActiveDesign(DESIGN_NAME)
oEditor = oDesign.SetActiveEditor("3D Modeler")
oEditor.SetModelUnits(["NAME:Units Parameter", "Units:=", "mm", "Rescale:=", False])

# ==============================================================================
# 3. KHAI BAO BIEN CUC BO & VAT LIEU FR-4
# ==============================================================================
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

# ==============================================================================
# 4. DUNG HINH 3D
# ==============================================================================
# 4.1 De dien moi FR-4 (Substrate): X in [-Ws/2, Ws/2], Y in [0, Ls], Z in [0, h]
oEditor.CreateBox(
    [
        "NAME:BoxParameters",
        "XPosition:=", "-Ws/2", "YPosition:=", "0mm", "ZPosition:=", "0mm",
        "XSize:=", "Ws", "YSize:=", "Ls", "ZSize:=", "h",
    ],
    [
        "NAME:Attributes",
        "Name:=", "Substrate", "Flags:=", "", "Color:=", "(0 128 0)",
        "Transparency:=", 0.45, "PartCoordinateSystem:=", "Global", "UDMId:=", "",
        "MaterialValue:=", "\"{0}\"".format(SUB_NAME),
        "SurfaceMaterialValue:=", "\"\"", "SolveInside:=", True,
        "IsMaterialEditable:=", True, "UseMaterialAppearance:=", False,
        "IsLightweight:=", False,
    ]
)

# 4.2 MAT TREN (z = h): Monopole ban nguyet trai + Feed 50 ohm + Mau chu nhat L2
create_circle_z(oEditor, "Top_Patch", "0mm", "Yc", "h", "R", "(200 100 0)", 0.1)
create_rect_z(oEditor, "Top_CutRight", "0mm", "Yc - R - 1mm", "h", "R + 1mm", "2*R + 2mm")
oEditor.Subtract(
    ["NAME:Selections", "Blank Parts:=", "Top_Patch", "Tool Parts:=", "Top_CutRight"],
    ["NAME:SubtractParameters", "KeepOriginals:=", False]
)

# Duong tiep dien vi dai 50 ohm (mep phai nam tai X = 0, noi sau 1mm vao ban nguyet de Unite sach)
create_rect_z(oEditor, "Top_Feed", "-Wf", "0mm", "h", "Wf", "H_base + 1mm", "(200 100 0)", 0.1)

# Mau chu nhat ben trai (dai W_stub tu mep trai -Ws/2 vao trong ban nguyet)
create_rect_z(oEditor, "Top_Stub_L2", "-Ws/2", "Yc - L2/2", "h", "W_stub + 1mm", "L2", "(200 100 0)", 0.1)

oEditor.Unite(
    ["NAME:Selections", "Selections:=", "Top_Patch,Top_Feed,Top_Stub_L2"],
    ["NAME:UniteParameters", "KeepOriginals:=", False]
)

# 4.3 MAT DUOI (z = 0): Ground + Phan kim loai bu + Cac khe khoet (W1, Slot_L, Semi_R, Rect_R)
create_rect_z(oEditor, "Ground", "-Ws/2", "0mm", "0mm", "Ws", "H_base", "(160 160 160)", 0.2)
create_rect_z(oEditor, "Gnd_UpperRight", "0mm", "H_base", "0mm", "Ws/2", "Ls - H_base", "(160 160 160)", 0.2)
oEditor.Unite(
    ["NAME:Selections", "Selections:=", "Ground,Gnd_UpperRight"],
    ["NAME:UniteParameters", "KeepOriginals:=", False]
)

# Khe (a): Ban nguyet bu ben phai (X >= 0)
create_circle_z(oEditor, "Slot_Semi_R", "0mm", "Yc", "0mm", "R")
create_rect_z(oEditor, "Slot_CutLeft", "-R - 1mm", "Yc - R - 1mm", "0mm", "R + 1mm", "2*R + 2mm")
oEditor.Subtract(
    ["NAME:Selections", "Blank Parts:=", "Slot_Semi_R", "Tool Parts:=", "Slot_CutLeft"],
    ["NAME:SubtractParameters", "KeepOriginals:=", False]
)

# Khe (b): Khe chu nhat ben phai (cao L2, keo qua mep phai 0.5mm de cat dut sach)
create_rect_z(oEditor, "Slot_Rect_R", "R - 0.5mm", "Yc - L2/2", "0mm", "W_stub + 1mm", "L2")

# Khe (c): Khe ngang ben trai (dai W_slot_L = 12.85mm, cach day H_gnd_L = 12mm)
create_rect_z(oEditor, "Slot_Left_H", "-Ws/2 - 0.5mm", "H_gnd_L", "0mm", "W_slot_L + 0.5mm", "s_gap")

# Khe (d): Khe chu L ben phai (nhanh ngang dai W1 = 13.85mm o Y=13..14, nhanh doc o dau trong Y=12..14)
create_rect_z(oEditor, "Slot_L_H", "Ws/2 - W1", "H_gnd_R", "0mm", "W1 + 0.5mm", "s_gap")
create_rect_z(oEditor, "Slot_L_V", "Ws/2 - W1", "H_gnd_R - s_gap", "0mm", "s_gap", "2*s_gap")

oEditor.Subtract(
    ["NAME:Selections", "Blank Parts:=", "Ground", "Tool Parts:=", "Slot_Semi_R,Slot_Rect_R,Slot_Left_H,Slot_L_H,Slot_L_V"],
    ["NAME:SubtractParameters", "KeepOriginals:=", False]
)

# 4.4 TAM CONG TIEP DIEN LUMPED PORT (dung CreatePolyline 4 dinh 3D tranh nham truc Width/Height)
oEditor.CreatePolyline(
    [
        "NAME:PolylineParameters",
        "IsPolylineCovered:=", True,
        "IsPolylineClosed:=", True,
        [
            "NAME:PolylinePoints",
            ["NAME:PLPoint", "X:=", "-Wf", "Y:=", "0mm", "Z:=", "0mm"],
            ["NAME:PLPoint", "X:=", "0mm", "Y:=", "0mm", "Z:=", "0mm"],
            ["NAME:PLPoint", "X:=", "0mm", "Y:=", "0mm", "Z:=", "h"],
            ["NAME:PLPoint", "X:=", "-Wf", "Y:=", "0mm", "Z:=", "h"],
            ["NAME:PLPoint", "X:=", "-Wf", "Y:=", "0mm", "Z:=", "0mm"],
        ],
        [
            "NAME:PolylineSegments",
            ["NAME:PLSegment", "SegmentType:=", "Line", "StartIndex:=", 0, "NoOfPoints:=", 2],
            ["NAME:PLSegment", "SegmentType:=", "Line", "StartIndex:=", 1, "NoOfPoints:=", 2],
            ["NAME:PLSegment", "SegmentType:=", "Line", "StartIndex:=", 2, "NoOfPoints:=", 2],
            ["NAME:PLSegment", "SegmentType:=", "Line", "StartIndex:=", 3, "NoOfPoints:=", 2],
        ],
        [
            "NAME:PolylineXSection",
            "XSectionType:=", "None",
            "XSectionOrient:=", "Auto",
            "XSectionWidth:=", "0mm",
            "XSectionTopWidth:=", "0mm",
            "XSectionHeight:=", "0mm",
            "XSectionNumSegments:=", "0",
            "XSectionBendType:=", "Corner",
        ],
    ],
    rect_attrs("PortSheet", "(255 0 0)", 0.2),
)

# 4.5 HOP BUC XA AIRBOX (boc deu 6 phia voi khoang dem AirPad = 45mm >= lambda0/4 @ 2.0 GHz)
oEditor.CreateBox(
    [
        "NAME:BoxParameters",
        "XPosition:=", "-Ws/2 - AirPad",
        "YPosition:=", "-AirPad",
        "ZPosition:=", "-AirPad",
        "XSize:=", "Ws + 2*AirPad",
        "YSize:=", "Ls + 2*AirPad",
        "ZSize:=", "h + 2*AirPad",
    ],
    [
        "NAME:Attributes",
        "Name:=", "AirBox", "Flags:=", "", "Color:=", "(128 128 255)",
        "Transparency:=", 0.92, "PartCoordinateSystem:=", "Global", "UDMId:=", "",
        "MaterialValue:=", "\"vacuum\"", "SurfaceMaterialValue:=", "\"\"",
        "SolveInside:=", True, "IsMaterialEditable:=", True,
        "UseMaterialAppearance:=", False, "IsLightweight:=", False,
    ]
)

# ==============================================================================
# 5. RANH GIOI, PORT 50 OHM & EP LUOI MIN KHE HEP
# ==============================================================================
oBoundary = oDesign.GetModule("BoundarySetup")
oBoundary.AssignPerfectE([
    "NAME:PerfE_Metals",
    "Objects:=", ["Top_Patch", "Ground"],
    "InfGroundPlane:=", False,
])

oBoundary.AssignRadiation([
    "NAME:Rad1",
    "Objects:=", ["AirBox"],
    "IsFssReference:=", False,
    "IsForPML:=", False,
])

oBoundary.AssignLumpedPort([
    "NAME:P1",
    "Objects:=", ["PortSheet"],
    "Modes:=", [[
        "NAME:Mode1",
        "ModeNum:=", 1,
        "UseIntLine:=", True,
        ["NAME:IntLine", "Start:=", ["-Wf/2", "0mm", "0mm"], "End:=", ["-Wf/2", "0mm", "h"]],
        "AlignmentGroup:=", 0,
        "CharImp:=", "Zpi",
        "RenormImp:=", "50ohm",
    ]],
    "ShowReporterFilter:=", False,
    "ReporterFilter:=", [True],
    "DoDeembed:=", False,
    "RenormalizeAllTerminals:=", True,
])

# Ep luoi min <= 0.5 mm (<= s_gap/2) cho ca 2 mat kim loai chua khe/stub hep
oMesh = oDesign.GetModule("MeshSetup")
oMesh.AssignLengthOp([
    "NAME:Fine_Slot_Mesh",
    "RefineInside:=", False,
    "Objects:=", ["Top_Patch", "Ground"],
    "RestrictLength:=", True,
    "MaxLength:=", "0.5mm",
])

# ==============================================================================
# 6. SOLUTION SETUP (Multi-Frequency cho ca 2 bang CP) & SWEEP
# ==============================================================================
oAnalysis = oDesign.GetModule("AnalysisSetup")
oAnalysis.InsertSetup("HfssDriven", [
    "NAME:Setup1",
    "AdaptMultipleFreqs:=", True,
    [
        "NAME:MultipleAdaptiveFreqsSetup",
        "{0}GHz:=".format(F_LOW_CP_GHZ), [0.02],
        "{0}GHz:=".format(F_HIGH_CP_GHZ), [0.02],
        "{0}GHz:=".format(F_HIGH_IM_GHZ), [0.02],
    ],
    "MaximumPasses:=", 20,
    "MinimumPasses:=", 2,
    "MinimumConvergedPasses:=", 2,
    "PercentRefinement:=", 30,
    "IsEnabled:=", True,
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

# Sweep 1: Interpolating (2.0 - 7.0 GHz) cho S11 & Smith chart muot, nhanh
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

# Sweep 2: Discrete (SaveFields=True) de ve AR & RealizedGain RHCP/LHCP theo tan so
oAnalysis.InsertFrequencySweep("Setup1", [
    "NAME:Sweep_FF",
    "IsEnabled:=", True,
    "RangeType:=", "LinearStep",
    "RangeStart:=", F_FF_START,
    "RangeEnd:=", F_FF_END,
    "RangeStep:=", F_STEP_DISCRETE,
    "Type:=", "Discrete",
    "SaveFields:=", True,
    "SaveRadFields:=", True,
    "ExtrapToDC:=", False,
])

# ==============================================================================
# 7. FAR FIELD SPHERE & TAO SAN 5 DO THI NGHIEM THU (S11, Smith, AR, Gain, Pattern)
# ==============================================================================
oRad = oDesign.GetModule("RadField")
oRad.InsertFarFieldSphereSetup([
    "NAME:2D_Cuts",
    "UseCustomRadiationSurface:=", False,
    "ThetaStart:=", "-180deg", "ThetaStop:=", "180deg", "ThetaStep:=", "2deg",
    "PhiStart:=", "0deg", "PhiStop:=", "90deg", "PhiStep:=", "90deg",
    "UseLocalCS:=", False,
])

oReport = oDesign.GetModule("ReportSetup")
oReport.CreateReport(
    "S11_dB", "Modal Solution Data", "XY Plot", "Setup1 : Sweep_S11",
    ["Domain:=", "Sweep"], ["Freq:=", ["All"]],
    ["X Component:=", "Freq", "Y Component:=", ["dB(S(1,1))"]], []
)
oReport.CreateReport(
    "Input_Impedance_Smith", "Modal Solution Data", "Smith Plot", "Setup1 : Sweep_S11",
    ["Domain:=", "Sweep"], ["Freq:=", ["All"]],
    ["Polar Component:=", ["S(1,1)"]], []
)
oReport.CreateReport(
    "AxialRatio_Boresight_dB", "Far Fields", "Rectangular Plot", "Setup1 : Sweep_FF",
    ["Context:=", "2D_Cuts"],
    ["Freq:=", ["All"], "Phi:=", ["0deg"], "Theta:=", ["0deg"]],
    ["X Component:=", "Freq", "Y Component:=", ["dB(AxialRatioValue)"]], []
)
oReport.CreateReport(
    "CP_Gain_Boresight", "Far Fields", "Rectangular Plot", "Setup1 : Sweep_FF",
    ["Context:=", "2D_Cuts"],
    ["Freq:=", ["All"], "Phi:=", ["0deg"], "Theta:=", ["0deg"]],
    ["X Component:=", "Freq", "Y Component:=", ["dB(RealizedGainRHCP)", "dB(RealizedGainLHCP)"]], []
)
oReport.CreateReport(
    "CP_Pattern_2D", "Far Fields", "Radiation Pattern", "Setup1 : LastAdaptive",
    ["Context:=", "2D_Cuts"],
    ["Theta:=", ["All"], "Phi:=", ["0deg", "90deg"], "Freq:=", ["{0}GHz".format(F_LOW_CP_GHZ), "{0}GHz".format(F_HIGH_CP_GHZ)]],
    ["Ang Component:=", "Theta", "Mag Component:=", ["dB(RealizedGainRHCP)", "dB(RealizedGainLHCP)"]], []
)

oEditor.FitAll()

if RUN_SIMULATION:
    oProject.Save()
    oDesign.AnalyzeAll()
