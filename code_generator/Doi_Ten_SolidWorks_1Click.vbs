' ==============================================================================
' TOOL 1-CLICK: TỰ ĐỘNG ĐỔI TÊN 24 CHI TIẾT TRONG SOLIDWORKS SANG TIẾNG VIỆT V5
' Nhấp đúp chuột vào file này khi cụm lắp ráp đang mở trong SolidWorks
' ==============================================================================
Dim swApp, swModel, swAssy, vComps, swComp
Dim compNames(23)
Dim i, countRenamed, bOldSetting, bRet

compNames(0)  = "01_Vo_Mat_Tren_Part1"
compNames(1)  = "02_Vo_Mat_Duoi_Part2"
compNames(2)  = "03_Dong_Co_NEMA17"
compNames(3)  = "04_Khop_Noi_Mem"
compNames(4)  = "05_Truc_Vit_Me_T8"
compNames(5)  = "06_Dai_Oc_Dong_T8"
compNames(6)  = "07_Con_Truot_Pittong_Part7"
compNames(7)  = "08_Gia_Do_Xy_Lanh_Part9"
compNames(8)  = "09_Ga_Dau_Kim_Part10"
compNames(9)  = "10_Dau_Sung_Cuc_Am_Part11"
compNames(10) = "11_Vong_Ban_Cuc_Am_Part11B"
compNames(11) = "12_Than_Xy_Lanh"
compNames(12) = "13_Can_Pittong"
compNames(13) = "14_Nap_Mo_Nhanh_Xy_Lanh"
compNames(14) = "15_La_Dong_Tiep_Xuc_Cao_Ap"
compNames(15) = "16_Module_Cao_Ap_7kV"
compNames(16) = "17_Driver_A4988"
compNames(17) = "18_Arduino_Nano"
compNames(18) = "19_Mach_Ha_Ap_Buck_5V"
compNames(19) = "20_Co_Bop_Phun_Nano"
compNames(20) = "21_Chiet_Ap_Toc_Do"
compNames(21) = "22_Cong_Tac_Nguon_KCD1"
compNames(22) = "23_Cong_Nguon_DC_12V"
compNames(23) = "24_Nap_Day_Bang_Baseplate"

On Error Resume Next
Set swApp = GetObject(, "SldWorks.Application")
If swApp Is Nothing Then
    MsgBox "Khong the ket noi truc tiep toi SolidWorks qua Windows Script (co the do quyen Admin)." & vbCrLf & _
           "BAN HAY DUNG MACRO TRUC TIEP TRONG SOLIDWORKS:" & vbCrLf & _
           "1. Trong SolidWorks, vao Tools > Macro > New... (hoac Edit)" & vbCrLf & _
           "2. Mo tep 'Doi_Ten_Linh_Kien_SolidWorks.vba' va nhan F5 de chay!", vbExclamation, "Thong bao SolidWorks"
    WScript.Quit
End If

Set swModel = swApp.ActiveDoc
If swModel Is Nothing Then
    MsgBox "Vui long mo file lap rap Sung_Phun_Nano trong SolidWorks truoc khi chay!", vbExclamation, "Thong bao"
    WScript.Quit
End If

Set swAssy = swModel
vComps = swAssy.GetComponents(False)
If IsEmpty(vComps) Then
    MsgBox "Khong tim thay linh kien nao trong cum lap rap!", vbExclamation, "Thong bao"
    WScript.Quit
End If

bOldSetting = swApp.GetUserPreferenceToggle(18) ' 18 = swExtRefUpdateCompNames
swApp.SetUserPreferenceToggle 18, False

countRenamed = 0
For i = 0 To UBound(vComps)
    If i <= 23 Then
        Set swComp = vComps(i)
        bRet = swComp.Select4(False, Nothing, False)
        swComp.Name2 = compNames(i)
        countRenamed = countRenamed + 1
    End If
Next

swApp.SetUserPreferenceToggle 18, bOldSetting
swModel.ForceRebuild3 True

MsgBox "DA DOI TEN THANH CONG " & countRenamed & " CHI TIET SANG TIENG VIET TRONG SOLIDWORKS!", vbInformation, "Thanh cong"
