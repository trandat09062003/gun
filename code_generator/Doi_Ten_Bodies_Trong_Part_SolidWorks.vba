' ==============================================================================
' SOLIDWORKS MACRO: DOI TEN TOAN BO SOLID BODIES TRONG PART SANG TIENG VIET CHUAN
' Huong dan su dung:
' 1. Mo SolidWorks voi file geometry_0 (Part dang mo)
' 2. Vao Tools > Macro > Run...
' 3. Chon tep Doi_Ten_Bodies_Trong_Part_SolidWorks.vba va nhan Open
' -> Toan bo Imported1, Imported2... se duoc doi thanh ten tieng Viet chuan 100%!
' ==============================================================================
Dim swApp As Object
Dim swModel As Object
Dim swPart As Object
Dim vBodies As Variant
Dim swBody As Object
Dim i As Long
Dim partNames(23) As String

Sub main()
    Set swApp = Application.SldWorks
    Set swModel = swApp.ActiveDoc
    If swModel Is Nothing Then
        MsgBox "Vui long mo file Part trong SolidWorks truoc khi chay!", vbExclamation, "Thong bao"
        Exit Sub
    End If
    
    If swModel.GetType <> 1 Then ' 1 = swDocPART
        MsgBox "Tep tin dang mo khong phai la tep Part (.sldprt)!", vbExclamation, "Thong bao"
        Exit Sub
    End If

    partNames(0)  = "01_Vo_Mat_Tren_Part1"
    partNames(1)  = "02_Vo_Mat_Duoi_Part2"
    partNames(2)  = "03_Dong_Co_NEMA17"
    partNames(3)  = "04_Khop_Noi_Mem"
    partNames(4)  = "05_Truc_Vit_Me_T8"
    partNames(5)  = "06_Dai_Oc_Dong_T8"
    partNames(6)  = "07_Con_Truot_Pittong_Part7"
    partNames(7)  = "08_Gia_Do_Xy_Lanh_Part9"
    partNames(8)  = "09_Ga_Dau_Kim_Part10"
    partNames(9)  = "10_Dau_Sung_Cuc_Am_Part11"
    partNames(10) = "11_Vong_Ban_Cuc_Am_Part11B"
    partNames(11) = "12_Than_Xy_Lanh"
    partNames(12) = "13_Can_Pittong"
    partNames(13) = "14_Nap_Mo_Nhanh_Xy_Lanh"
    partNames(14) = "15_La_Dong_Tiep_Xuc_Cao_Ap"
    partNames(15) = "16_Module_Cao_Ap_7kV"
    partNames(16) = "17_Driver_A4988"
    partNames(17) = "18_Arduino_Nano"
    partNames(18) = "19_Mach_Ha_Ap_Buck_5V"
    partNames(19) = "20_Co_Bop_Phun_Nano"
    partNames(20) = "21_Chiet_Ap_Toc_Do"
    partNames(21) = "22_Cong_Tac_Nguon_KCD1"
    partNames(22) = "23_Cong_Nguon_DC_12V"
    partNames(23) = "24_Nap_Day_Bang_Baseplate"

    Set swPart = swModel
    vBodies = swPart.GetBodies2(0, True) ' 0 = swSolidBody
    
    If IsEmpty(vBodies) Then
        MsgBox "Khong tim thay Solid Body nao trong Part nay!", vbExclamation, "Thong bao"
        Exit Sub
    End If
    
    Dim count As Long
    count = 0
    For i = 0 To UBound(vBodies)
        Set swBody = vBodies(i)
        If i <= 23 Then
            swBody.Name = partNames(i)
        Else
            swBody.Name = "Chi_Tiet_Phu_" & (i + 1)
        End If
        count = count + 1
    Next i
    
    swModel.ForceRebuild3 True
    MsgBox "DA DOI TEN THANH CONG " & count & " SOLID BODIES TRONG SOLIDWORKS SANG TIENG VIET!", vbInformation, "Hoan Tat Chuyen Nghiep"
End Sub

