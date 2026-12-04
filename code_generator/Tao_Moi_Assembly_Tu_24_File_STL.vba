' ==============================================================================
' SOLIDWORKS MACRO: TỰ ĐỘNG TẠO ASSEMBLY MỚI TỪ 24 FILE STL CÓ TÊN TIẾNG VIỆT
' Vị trí các file STL: C:\Users\Public\Documents\Altium\08052026\Gun\3D_Files\
' ==============================================================================

Dim swApp As Object
Dim swAssy As Object
Dim swComp As Object
Dim stlFolder As String
Dim stlFiles(23) As String
Dim i As Long

Sub main()
    Set swApp = Application.SldWorks

    stlFolder = "C:\Users\Public\Documents\Altium\08052026\Gun\3D_Files\"

    stlFiles(0)  = "01_Vo_Mat_Tren_Part1.stl"
    stlFiles(1)  = "02_Vo_Mat_Duoi_Part2.stl"
    stlFiles(2)  = "03_Dong_Co_NEMA17.stl"
    stlFiles(3)  = "04_Khop_Noi_Mem.stl"
    stlFiles(4)  = "05_Truc_Vit_Me_T8.stl"
    stlFiles(5)  = "06_Dai_Oc_Dong_T8.stl"
    stlFiles(6)  = "07_Con_Truot_Pittong_Part7.stl"
    stlFiles(7)  = "08_Gia_Do_Xy_Lanh_Part9.stl"
    stlFiles(8)  = "09_Ga_Dau_Kim_Part10.stl"
    stlFiles(9)  = "10_Dau_Sung_Cuc_Am_Part11.stl"
    stlFiles(10) = "11_Vong_Ban_Cuc_Am_Part11B.stl"
    stlFiles(11) = "12_Than_Xy_Lanh.stl"
    stlFiles(12) = "13_Can_Pittong.stl"
    stlFiles(13) = "14_Nap_Mo_Nhanh_Xy_Lanh.stl"
    stlFiles(14) = "15_La_Dong_Tiep_Xuc_Cao_Ap.stl"
    stlFiles(15) = "16_Module_Cao_Ap_7kV.stl"
    stlFiles(16) = "17_Driver_A4988.stl"
    stlFiles(17) = "18_Arduino_Nano.stl"
    stlFiles(18) = "19_Mach_Ha_Ap_Buck_5V.stl"
    stlFiles(19) = "20_Co_Bop_Phun_Nano.stl"
    stlFiles(20) = "21_Chiet_Ap_Toc_Do.stl"
    stlFiles(21) = "22_Cong_Tac_Nguon_KCD1.stl"
    stlFiles(22) = "23_Cong_Nguon_DC_12V.stl"
    stlFiles(23) = "24_Nap_Day_Bang_Baseplate.stl"

    Set swAssy = swApp.NewDocument(swApp.GetUserPreferenceStringValue(1), 0, 0, 0)
    If swAssy Is Nothing Then
        Set swAssy = swApp.NewAssembly
    End If

    If swAssy Is Nothing Then
        MsgBox "Không thể tạo tài liệu Assembly mới!", vbCritical, "Lỗi"
        Exit Sub
    End If

    For i = 0 To 23
        Dim fullPath As String
        fullPath = stlFolder & stlFiles(i)
        Set swComp = swAssy.AddComponent5(fullPath, 0, "", False, "", 0, 0, 0)
        If Not swComp Is Nothing Then
            swComp.Fix
        End If
    Next i

    swAssy.ViewZoomtofit2
    swAssy.ForceRebuild3 True

    MsgBox "Đã tạo thành công Assembly SolidWorks từ 24 chi tiết STL với đầy đủ tên tiếng Việt!", vbInformation, "Hoàn tất"
End Sub

