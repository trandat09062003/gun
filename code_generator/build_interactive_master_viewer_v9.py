import os
import sys
import json
import trimesh

print("=======================================================================")
print("  TẠO MÔ PHỎNG 3D WEBGL HTML V9 PRO - CHUẨN SÁNG CHẾ & DFM MASTER    ")
print("  1. CỬA SỔ VÀ NẮP MỞ NHANH PART 14 MỞ TOÀN CHIỀU DÀI (X = 93..292mm)   ")
print("  2. CƠ CẤU BẢN LỀ XOAY (104, 50) & KHÓA NAM CHÂM N52 CHO NẮP PART 14  ")
print("  3. GIẮC KẸP ĐỒNG CAO ÁP PART 15 TỰ ĐỘNG GÀI KIM PHUN (AUTO-DOCKING)   ")
print("  4. CON TRƯỢT PART 7 & GIÁ ĐỠ PART 8 RÃNH CHỮ U VÁT MÉP TỰ ĐỊNH TÂM    ")
print("  5. TOÀN BỘ LINH KIỆN TAY CẦM (ARDUINO, BUCK, HV, A4988) CÓ BỆ ĐỠ LIỀN")
print("  6. THÊM TÍNH NĂNG MÔ PHỎNG THAY BƠM NANO TỰ ĐỘNG 3S (ANIMATION 3D)  ")
print("  7. GÓC XOAY CAMERA 360 ĐỘ TOÀN DIỆN: SOI CHI TIẾT ĐÁY SÚNG & CÁC CỔNG")
print("=======================================================================")

output_dir = r"C:\Users\Public\Documents\Altium\08052026\Gun\3D_Files"
html_out_root = r"C:\Users\Public\Documents\Altium\08052026\Gun\Sung_Phun_Nano_3D_Viewer_Pro.html"

# Bảng thông số kỹ thuật 24 chi tiết tiêu chuẩn V9 Pro
components_meta = {
    '01_Vo_Mat_Tren_Part1': {
        'label': '01. Vỏ Súng Mặt Trên (Part 1)',
        'desc': 'Nửa vỏ trên (Z > 0) tích hợp Vòm bảo vệ cò (Trigger Guard), cửa sổ thay bơm nano toàn chiều dài 199mm (X = 93..292mm), lỗ cối bản lề nắp Part 14 tại (104.0, 50.0), 2 hốc nam châm N52, khe hở núm chiết áp nhô 4.0mm, cửa sổ nạp code USB Type-C, bệ đỡ Mạch Buck 5V, rãnh trượt Arduino Nano và vấu ốc gia cường.',
        'color': '#94a3b8', 'opacity': 0.22, 'default_visible': False, 'explode': [0, 0, 50]
    },
    '02_Vo_Mat_Duoi_Part2': {
        'label': '02. Vỏ Súng Mặt Dưới (Part 2 - Khung Bệ Máy)',
        'desc': 'Nửa vỏ dưới (Z < 0) làm khung chịu lực, tích hợp bệ đỡ Mạch Buck 5V tầng đáy, rãnh trượt ngang Arduino Nano tầng giữa, bệ đỡ đáy Module 7kV, bệ bắt vi công tắc Omron SS-5GL, trụ xoay cò bóp phi 3mm, lỗ cối bản lề nắp Part 14 tại (104.0, 50.0), 2 hốc nam châm N52 và vách ngăn cách nhiệt 3.0mm cách ly Driver A4988 khỏi NEMA 17.',
        'color': '#64748b', 'opacity': 0.35, 'default_visible': True, 'explode': [0, 0, -45]
    },
    '03_Dong_Co_NEMA17': {
        'label': '03. Động Cơ Bước NEMA 17 (Nguồn Động Lực)',
        'desc': 'Động cơ bước góc bước 1.8 độ, momen xoắn 0.28 N.m, đặt đồng tâm Y = 14.0mm (X = 50.5..84.5mm), trục động cơ phi 5mm lắp chìm 100% đồng trục bên trong khớp nối mềm D19L25, triệt tiêu hoàn toàn rung đảo.',
        'color': '#1e293b', 'opacity': 1.0, 'default_visible': True, 'explode': [-40, 0, 0]
    },
    '04_Khop_Noi_Mem': {
        'label': '04. Khớp Nối Mềm D19L25',
        'desc': 'Khớp nối nhôm lò xo bù sai lệch tâm trục giữa động cơ bước và trục vít me T8, triệt tiêu rung giật khi khởi động và đảo chiều.',
        'color': '#cbd5e1', 'opacity': 1.0, 'default_visible': True, 'explode': [-20, 0, 0]
    },
    '05_Truc_Vit_Me_T8': {
        'label': '05. Trục Vít Me T8 Bước 2mm',
        'desc': 'Trục thép không gỉ Inox 304 gia công chính xác bước ren 2mm, biến đổi chuyển động quay thành chuyển động tịnh tiến đẩy pittong siêu mượt.',
        'color': '#e2e8f0', 'opacity': 1.0, 'default_visible': True, 'explode': [0, 15, 0]
    },
    '06_Dai_Oc_Dong_T8': {
        'label': '06. Đai Ốc Đồng Ren T8',
        'desc': 'Đai ốc đồng thau chống mài mòn bắt chặt vào con trượt Part 07, truyền động mượt mà không có độ rơ đảo chiều.',
        'color': '#eab308', 'opacity': 1.0, 'default_visible': True, 'explode': [10, 15, 0]
    },
    '07_Con_Truot_Pittong_Part7': {
        'label': '07. Con Trượt Pittong Rãnh Ngàm Chữ T Vát Mép (Part 7)',
        'desc': 'Con trượt gắn liền đai ốc đồng T8 trượt trên 2 ray thép phi 5mm. Tháp đẩy tích hợp rãnh ngàm chữ T vát miệng phễu 45 độ hở mặt trên để đĩa đuôi cần pittong thả lọt thẳng đứng từ trên xuống, tự động định tâm và khóa cứng theo phương đẩy/kéo!',
        'color': '#3b82f6', 'opacity': 1.0, 'default_visible': True, 'explode': [20, 20, 0]
    },
    '08_Gia_Do_Xy_Lanh_Part9': {
        'label': '08. Giá Đỡ Xy-Lanh Máng Chữ U & Khóa Tai Bích (Part 9 Sáng Chế)',
        'desc': 'Máng đỡ bán nguyệt chữ U hở mặt trên (R = 8.8mm) kèm rãnh kẹp tai bích (flange slot rộng 3.6mm, R = 15.5mm) vát miệng phễu 45 độ. Khi mở nắp Part 14, người dùng thả thẳng xy-lanh 20ml từ trên xuống lọt khít trong 1 giây, khóa cứng xy-lanh không trôi dọc trục X!',
        'color': '#22c55e', 'opacity': 1.0, 'default_visible': True, 'explode': [0, 35, 0]
    },
    '09_Ga_Dau_Kim_Part10': {
        'label': '09. Gá Đầu Kim Inox & Ổ Giắc Cao Áp (Part 10 Sáng Chế)',
        'desc': 'Máng đỡ chữ U hở mặt trên ôm trọn chuôi côn Luer-Lock khi thả xy-lanh từ trên xuống. Đáy máng tích hợp ổ ngàm lắp giắc kẹp lá đồng tiếp xúc cao áp đàn hồi tự động Part 15 truyền trực tiếp điện thế +7kV vào thân kim tiêm.',
        'color': '#f59e0b', 'opacity': 1.0, 'default_visible': True, 'explode': [0, 40, 0]
    },
    '10_Dau_Sung_Cuc_Am_Part11': {
        'label': '10. Đầu Súng Cách Điện Côn 6 Cấp (Part 11 Sáng Chế)',
        'desc': 'Ống bọc cách điện đa tầng tăng chiều dài đường rò bề mặt, cách ly an toàn điện trường 7kV với môi trường ngoài.',
        'color': '#f8fafc', 'opacity': 1.0, 'default_visible': True, 'explode': [50, 0, 0]
    },
    '11_Vong_Ban_Cuc_Am_Part11B': {
        'label': '11. Vòng Bản Cực Âm Faraday Lens (Part 11B)',
        'desc': 'Vòng đồng âm đồng tâm tạo thấu kính tĩnh điện hội tụ chùm tia nano bắn thẳng tâm vết thương, chống sợi bay tán xạ.',
        'color': '#d97706', 'opacity': 1.0, 'default_visible': True, 'explode': [65, 0, 0]
    },
    '12_Than_Xy_Lanh': {
        'label': '12. Thân Xy-Lanh Y Tế 20ml (Thay Nhanh Drop-in)',
        'desc': 'Ống tiêm chuẩn y tế Luer-Lock chứa dung dịch polymer, thả lọt vào máng chữ U Part 08, tai bích gài chặt trong rãnh khóa không bị xê dịch.',
        'color': '#38bdf8', 'opacity': 0.75, 'default_visible': True, 'explode': [0, 50, 0]
    },
    '13_Can_Pittong': {
        'label': '13. Cần Đẩy Pittong & Đĩa Khóa Đuôi',
        'desc': 'Cần pittong có vành đĩa đuôi thả lọt thẳng vào ngàm chữ T của con trượt Part 7. Khi con trượt tiến tới, cần ép vào lòng xy lanh đẩy dung dịch ra đầu kim.',
        'color': '#f1f5f9', 'opacity': 1.0, 'default_visible': True, 'explode': [15, 30, 0]
    },
    '14_Nap_Mo_Nhanh_Xy_Lanh': {
        'label': '14. Nắp Mở Nhanh Có Cánh Mở 2 Bên & Mỏ Bật (Part 14)',
        'desc': 'Nắp đậy bản lề dài 188.5mm tích hợp CÁNH MỞ CÔNG THÁI HỌC 2 BÊN (vươn ra Z = +-23.5mm, nhô ra 7.5mm mỗi bên vỏ) có máng móc ngón tay bên dưới và 4 gân khía chống trượt, kèm mỏ bật ngón cái phía trước (X = 296mm). Người dùng dùng ngón cái và ngón trỏ móc vào 2 cánh hoặc đẩy mỏ trước để mở cực kỳ nhẹ nhàng! Khi mở ngửa 80 độ, toàn bộ khoang lộ thiên 100%, nhấc thẳng xy-lanh ra vào trong 1 giây!',
        'color': '#0284c7', 'opacity': 0.88, 'default_visible': True, 'explode': [0, 45, 0]
    },
    '15_La_Dong_Tiep_Xuc_Cao_Ap': {
        'label': '15. Giắc Kẹp Đồng Cao Áp Đàn Hồi Tự Gài (Part 15 Auto-Docking)',
        'desc': 'Giắc kẹp bằng đồng phốt-pho đàn hồi dạng ngàm V tự định tâm. Đáy có mắt hàn dây cao áp 10kV đỏ, miệng loe chữ V đón kim tiêm phi 0.8mm thả xuống tự ngậm chặt, truyền điện thế +7kV ổn định, KHÔNG tóe lửa, nhấc ra dễ dàng không cần tháo ốc!',
        'color': '#eab308', 'opacity': 1.0, 'default_visible': True, 'explode': [0, 30, 0]
    },
    '16_Module_Cao_Ap_7kV': {
        'label': '16. Module Cao Áp 7kV (Khoang Đuôi Tầng Dưới)',
        'desc': 'Bộ tạo điện thế 7kV đúc kín epoxy nằm trên bệ đỡ đáy liền thân vỏ trong khoang đuôi súng (X = 6..50mm, Y = 4..24mm). Cách ly hoàn toàn khỏi báng súng và Arduino Nano. Dây cao áp đỏ chạy thẳng vào giắc Part 15 (+7kV) và dây đen ra vòng âm (-7kV).',
        'color': '#0f172a', 'opacity': 1.0, 'default_visible': True, 'explode': [0, -30, 0]
    },
    '17_Driver_A4988': {
        'label': '17. Driver A4988 Tản Nhiệt Nhôm (Khoang Đuôi Tầng Trên)',
        'desc': 'Driver A4988 kèm tản nhiệt nhôm bạc đặt trên gờ đỡ khoang đuôi tầng trên (X = 14..34mm, Y = 30..38mm), đối lưu thẳng lên 3 khe mang cá nóc đuôi súng. Cách ly hoàn toàn khỏi nhiệt NEMA 17 bởi vách ngăn 3.0mm.',
        'color': '#be185d', 'opacity': 1.0, 'default_visible': True, 'explode': [0, 25, 0]
    },
    '18_Arduino_Nano': {
        'label': '18. Vi Điều Khiển Arduino Nano (Nằm Ngang Tầng Giữa Báng Súng)',
        'desc': 'Bo mạch ATmega328P nằm ngang vững vàng trên 2 rãnh trượt dẫn hướng đúc liền thành vỏ (Y = -48..-37mm), NẰM TRÊN MẠCH HẠ ÁP BUCK 5V. Cổng USB Type-C quay thẳng ra cửa sổ gáy đuôi báng súng: Cắm cáp nạp code trực tiếp từ ngoài mà TUYỆT ĐỐI KHÔNG CẦN THÁO SÚNG!',
        'color': '#006ec3', 'opacity': 1.0, 'default_visible': True, 'explode': [-25, 0, 0]
    },
    '19_Mach_Ha_Ap_Buck_5V': {
        'label': '19. Mạch Hạ Áp Buck DC-DC 5V (Nâng Lên Gần Arduino, Y = -58mm)',
        'desc': 'Mạch Buck hạ áp công nghiệp được NÂNG LÊN CAO ĐỘ Y = -58mm (cách chân jack DC đáy 14mm, nằm ngay dưới Arduino Nano). Nằm trên 2 bệ đỡ đúc liền thành vỏ Part 1 & Part 2 (loại bỏ 100% hiện tượng lơ lửng), hạ 12V xuống 5.0V sạch cấp lên Arduino.',
        'color': '#0284c7', 'opacity': 1.0, 'default_visible': True, 'explode': [-15, 20, 0]
    },
    '20_Co_Bop_Phun_Nano': {
        'label': '20. Cò Bóp Phun Nano Công Thái Học (Part 20 Pro)',
        'desc': 'Cò bóp ngón trỏ công thái học to bản (dày 13.4mm, dài 36mm), lồi hẳn ra phía trước 12mm (X = 85.1mm) với máng tì đệm ngón trỏ, gờ chặn đuôi chống trượt và 4 gân khía 3D nổi. Chốt cam đuôi tác động vi công tắc Omron SS-5GL với độ nảy nhạy, cảm giác bấm rõ ràng và chắc chắn, xóa bỏ hoàn toàn cảm giác nhỏ như đồ chơi!',
        'color': '#ea580c', 'opacity': 1.0, 'default_visible': True, 'explode': [25, -15, 0]
    },
    '21_Chiet_Ap_Toc_Do': {
        'label': '21. Chiết Áp Bánh Xe B10K (Núm Xoay Nhô Ra Ngoài Cổ Súng 4.0mm)',
        'desc': 'Chiết áp xoay 10kΩ công nghiệp kèm bánh xe khía nhám đường kính phi 18mm nhô hẳn 4.0mm ra ngoài khe cổ súng để ngón cái lăn điều chỉnh. 3 chân nối trực tiếp vào 5V, chân Analog A0 và GND của Arduino Nano để thay đổi tốc độ phun từ 0.1 đến 5.0 ml/h!',
        'color': '#d97706', 'opacity': 1.0, 'default_visible': True, 'explode': [15, 10, 20]
    },
    '22_Cong_Tac_Nguon_KCD1': {
        'label': '22. Công Tắc Bập Bênh KCD1 Đỏ (Mặt Đáy Baseplate)',
        'desc': 'Khung viền nhựa đen bóng 15.0x10.5mm, phím bập bênh đỏ nghiêng 12 độ công thái học, ngàm đàn hồi snap-fit và 2 chân cắm kim loại mạ bạc.',
        'color': '#e11d48', 'opacity': 1.0, 'default_visible': True, 'explode': [0, -50, 0]
    },
    '23_Cong_Nguon_DC_12V': {
        'label': '23. Jack Cắm Nguồn DC 12V Kim Loại Ren M8 (Mặt Đáy Baseplate)',
        'desc': 'Jack cắm kim loại chuẩn 5.5x2.1mm dọc trục Y với vành kim loại phi 10.0mm, chốt đồng dương phi 2.1mm, thân ren M8 mạ niken và đai ốc lục giác siết chặt từ trong báng.',
        'color': '#e2e8f0', 'opacity': 1.0, 'default_visible': True, 'explode': [0, -45, 0]
    },
    '24_Nap_Day_Bang_Baseplate': {
        'label': '24. Nắp Đế Đáy Phẳng (Baseplate Đứng Bàn 90°)',
        'desc': 'Nắp đế phẳng đáy báng bắt bởi 4 vít M2.5 vát côn. Bố trí thẳng hàng Công tắc KCD1 và Jack nguồn DC 12V với khoảng cách an toàn 18mm, giúp súng đứng thẳng 90 độ vững chãi trên bàn.',
        'color': '#1e293b', 'opacity': 1.0, 'default_visible': True, 'explode': [0, -40, 0]
    }
}

print("Đang đọc và phân giải dữ liệu 24 linh kiện STL...")
parts_js = {}
for name, meta in components_meta.items():
    stl_path = os.path.join(output_dir, f"{name}.stl")
    if not os.path.exists(stl_path):
        print(f"  [!] Thiếu file STL: {stl_path}")
        continue
    mesh = trimesh.load(stl_path)
    
    verts = mesh.vertices.tolist()
    faces = mesh.faces.tolist()
    parts_js[name] = {
        'name': name,
        'label': meta['label'],
        'desc': meta['desc'],
        'color': meta['color'],
        'opacity': meta['opacity'],
        'default_visible': meta['default_visible'],
        'explode': meta['explode'],
        'vertices': verts,
        'faces': faces
    }
    print(f"  [OK] {name}: {len(verts)} đỉnh, {len(faces)} tam giác")

html_content = f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Súng Phun Sợi Nano Cao Áp Master V9 Pro - Chuẩn Sáng Chế & DFM</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; user-select: none; }}
        body {{
            background: radial-gradient(circle at 50% 40%, #1e293b 0%, #0f172a 60%, #020617 100%);
            color: #f8fafc;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            overflow: hidden;
            width: 100vw;
            height: 100vh;
        }}
        #canvas-container {{ width: 100%; height: 100%; position: absolute; top: 0; left: 0; }}
        
        /* Navigation Tabs Header */
        #mainHeader {{
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 48px;
            background: rgba(15, 23, 42, 0.95);
            backdrop-filter: blur(12px);
            border-bottom: 1px solid rgba(56, 189, 248, 0.25);
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 20px;
            z-index: 100;
        }}
        .brand {{
            font-weight: 700;
            font-size: 15px;
            color: #38bdf8;
            letter-spacing: 0.5px;
            display: flex;
            align-items: center;
            gap: 8px;
        }}
        .badge-v8 {{
            background: linear-gradient(135deg, #0284c7, #38bdf8);
            color: #042f2e;
            font-size: 10px;
            font-weight: 800;
            padding: 2px 6px;
            border-radius: 4px;
            text-transform: uppercase;
        }}
        .nav-tabs {{ display: flex; gap: 4px; }}
        .nav-tab-btn {{
            background: transparent;
            border: 1px solid transparent;
            color: #94a3b8;
            padding: 6px 14px;
            border-radius: 6px;
            font-size: 13px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
        }}
        .nav-tab-btn:hover {{ color: #f8fafc; background: rgba(51, 65, 85, 0.5); }}
        .nav-tab-btn.active {{
            color: #38bdf8;
            background: rgba(56, 189, 248, 0.12);
            border-color: rgba(56, 189, 248, 0.35);
        }}

        /* Content Tabs */
        .tab-pane {{
            display: none;
            position: absolute;
            top: 48px;
            left: 0;
            width: 100%;
            height: calc(100% - 48px);
            overflow: auto;
        }}
        .tab-pane.active {{ display: block; }}

        /* Left Floating Control Panel */
        #controlPanel {{
            position: absolute;
            top: 60px;
            left: 16px;
            width: 320px;
            background: rgba(15, 23, 42, 0.88);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(56, 189, 248, 0.2);
            border-radius: 12px;
            padding: 14px;
            z-index: 50;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
            max-height: calc(100vh - 80px);
            overflow-y: auto;
        }}
        .panel-section-title {{
            font-size: 11px;
            font-weight: 700;
            color: #38bdf8;
            text-transform: uppercase;
            letter-spacing: 0.8px;
            margin-bottom: 8px;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}
        .btn-grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 6px; margin-top: 8px; }}
        .action-btn {{
            background: #1e293b;
            color: #f1f5f9;
            border: 1px solid #334155;
            padding: 7px 10px;
            border-radius: 6px;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
            text-align: center;
        }}
        .action-btn:hover {{ background: #38bdf8; color: #0f172a; border-color: #38bdf8; }}
        .action-btn.active {{ background: #0284c7; color: white; border-color: #38bdf8; }}
        .action-btn.highlight {{
            background: linear-gradient(135deg, #0284c7, #38bdf8);
            color: #0f172a;
            font-weight: 700;
            border: none;
            grid-column: span 2;
        }}
        .action-btn.highlight:hover {{
            background: linear-gradient(135deg, #38bdf8, #7dd3fc);
            color: #020617;
            box-shadow: 0 0 12px rgba(56, 189, 248, 0.5);
        }}

        /* Slider Controls */
        .slider-group {{ margin: 10px 0; }}
        .slider-label {{
            display: flex;
            justify-content: space-between;
            font-size: 12px;
            color: #cbd5e1;
            margin-bottom: 4px;
        }}
        input[type="range"] {{
            width: 100%;
            height: 5px;
            background: #334155;
            border-radius: 3px;
            outline: none;
            -webkit-appearance: none;
        }}
        input[type="range"]::-webkit-slider-thumb {{
            -webkit-appearance: none;
            width: 14px;
            height: 14px;
            border-radius: 50%;
            background: #38bdf8;
            cursor: pointer;
            box-shadow: 0 0 8px rgba(56, 189, 248, 0.8);
        }}

        /* Part List */
        .part-list {{ margin-top: 10px; display: flex; flex-direction: column; gap: 3px; max-height: 240px; overflow-y: auto; padding-right: 4px; }}
        .part-item {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 5px 8px;
            background: rgba(30, 41, 59, 0.6);
            border-radius: 4px;
            font-size: 11px;
            cursor: pointer;
            transition: all 0.15s ease;
        }}
        .part-item:hover {{ background: rgba(56, 189, 248, 0.15); }}
        .part-item.active {{ background: rgba(2, 132, 199, 0.35); border-left: 3px solid #38bdf8; }}
        .part-color-dot {{ width: 8px; height: 8px; border-radius: 50%; display: inline-block; margin-right: 6px; }}
        .eye-toggle {{ color: #64748b; font-size: 13px; cursor: pointer; padding: 2px 4px; }}
        .eye-toggle:hover {{ color: #38bdf8; }}
        .eye-toggle.hidden {{ color: #334155; text-decoration: line-through; }}

        /* Right Detail Inspector */
        #inspectorPanel {{
            position: absolute;
            top: 60px;
            right: 16px;
            width: 320px;
            background: rgba(15, 23, 42, 0.88);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(56, 189, 248, 0.2);
            border-radius: 12px;
            padding: 16px;
            z-index: 50;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
            transition: all 0.3s ease;
        }}
        .inspector-title {{ font-size: 15px; font-weight: 700; color: #38bdf8; margin-bottom: 6px; }}
        .inspector-desc {{ font-size: 12px; color: #cbd5e1; line-height: 1.5; }}
        .inspector-meta {{
            margin-top: 12px;
            padding-top: 10px;
            border-top: 1px solid rgba(51, 65, 85, 0.6);
            font-size: 11px;
            color: #94a3b8;
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 6px;
        }}
        .meta-tag {{ background: rgba(30, 41, 59, 0.8); padding: 4px 6px; border-radius: 4px; }}
        .meta-tag strong {{ color: #f1f5f9; }}

        /* Syringe Swap Banner */
        #swapBanner {{
            position: absolute;
            bottom: 24px;
            left: 50%;
            transform: translateX(-50%);
            background: rgba(15, 23, 42, 0.95);
            border: 1px solid #38bdf8;
            border-radius: 30px;
            padding: 10px 24px;
            display: flex;
            align-items: center;
            gap: 14px;
            box-shadow: 0 10px 30px rgba(56, 189, 248, 0.3);
            z-index: 60;
            display: none;
        }}
        #swapBanner.active {{ display: flex; animation: slideUp 0.3s ease; }}
        @keyframes slideUp {{
            from {{ opacity: 0; transform: translate(-50%, 20px); }}
            to {{ opacity: 1; transform: translate(-50%, 0); }}
        }}
        .swap-step-text {{ font-size: 13px; font-weight: 600; color: #f8fafc; }}
        .swap-progress {{ width: 120px; height: 6px; background: #334155; border-radius: 3px; overflow: hidden; }}
        .swap-progress-bar {{ width: 0%; height: 100%; background: #38bdf8; transition: width 0.1s linear; }}

        /* Documentation & BOM Tab Styles */
        .doc-container {{
            max-width: 1100px;
            margin: 24px auto;
            padding: 0 24px 60px 24px;
        }}
        .doc-card {{
            background: rgba(15, 23, 42, 0.85);
            border: 1px solid rgba(56, 189, 248, 0.2);
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 24px;
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.3);
        }}
        .doc-title {{
            font-size: 18px;
            font-weight: 700;
            color: #38bdf8;
            margin-bottom: 14px;
            display: flex;
            align-items: center;
            gap: 10px;
            border-bottom: 1px solid rgba(56, 189, 248, 0.2);
            padding-bottom: 10px;
        }}
        .info-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 16px;
            margin-top: 14px;
        }}
        .info-box {{
            background: rgba(30, 41, 59, 0.5);
            border-radius: 8px;
            padding: 14px;
            border-left: 4px solid #38bdf8;
        }}
        .info-box h3 {{ font-size: 14px; color: #f8fafc; margin-bottom: 6px; }}
        .info-box p, .info-box li {{ font-size: 12px; color: #cbd5e1; line-height: 1.6; }}
        .info-box ul {{ padding-left: 18px; margin-top: 6px; }}
        
        /* Table Styles */
        .data-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 12px;
            font-size: 12px;
        }}
        .data-table th {{
            background: rgba(30, 41, 59, 0.9);
            color: #38bdf8;
            text-align: left;
            padding: 10px;
            border-bottom: 2px solid rgba(56, 189, 248, 0.3);
        }}
        .data-table td {{
            padding: 8px 10px;
            border-bottom: 1px solid rgba(51, 65, 85, 0.4);
            color: #e2e8f0;
        }}
        .data-table tr:hover td {{ background: rgba(56, 189, 248, 0.08); }}
    </style>
</head>
<body>
    <!-- HEADER -->
    <header id="mainHeader">
        <div class="brand">
            <span>🔬 SÚNG PHUN NANO MASTER</span>
            <span class="badge-v8">V9 PRO INDUSTRIAL</span>
        </div>
        <div class="nav-tabs">
            <button class="nav-tab-btn active" onclick="switchTab('tab-3d')">🖥️ Mô Hình 3D Master</button>
            <button class="nav-tab-btn" onclick="switchTab('tab-mechanism')">🧪 Cơ Cấu Thay Bơm 3s</button>
            <button class="nav-tab-btn" onclick="switchTab('tab-wiring')">⚡ Sơ Đồ Điện & Nạp USB-C</button>
            <button class="nav-tab-btn" onclick="switchTab('tab-bom')">📋 Danh Mục Vật Tư BOM</button>
        </div>
    </header>

    <!-- TAB 1: 3D VIEWER -->
    <div id="tab-3d" class="tab-pane active">
        <div id="canvas-container"></div>

        <!-- CONTROL PANEL -->
        <div id="controlPanel">
            <div class="panel-section-title">
                <span>🎬 THAO TÁC NHANH</span>
            </div>
            <div class="btn-grid">
                <button class="action-btn highlight" id="btnSwapSyringe" onclick="startSyringeSwapAnimation()">🎬 Mô Phỏng Thay Bơm 3s</button>
                <button class="action-btn" id="btnToggleHatch" onclick="toggleHatch()">🚪 Mở / Đóng Nắp Part 14</button>
                <button class="action-btn" id="btnToggleShell">👁️ Mở Nửa Vỏ Part 1</button>
                <button class="action-btn" id="btnXRay">✨ Chế Độ X-Ray</button>
                <button class="action-btn" onclick="focusView('hatch')">🧪 Soi Cơ Cấu Ngàm U</button>
                <button class="action-btn" onclick="focusView('handle')">🔋 Soi Bệ Đỡ & USB-C</button>
                <button class="action-btn" onclick="focusView('needle')">⚡ Soi Giắc Kẹp +7kV</button>
                <button class="action-btn" id="btnToggleGrid" onclick="toggleGrid()">🌐 Lưới Nền: Bật/Tắt</button>
            </div>

            <div class="panel-section-title" style="margin-top: 14px;">
                <span>🧭 GÓC NHÌN CAMERA TRỰC QUAN</span>
            </div>
            <div class="btn-grid">
                <button class="action-btn highlight" onclick="setCameraView('bottom')">🔻 Xem Đáy Súng (Bottom)</button>
                <button class="action-btn" onclick="setCameraView('top')">🔺 Xem Mặt Trên (Top)</button>
                <button class="action-btn" onclick="setCameraView('iso')">📐 Phối Cảnh (Iso 3D)</button>
                <button class="action-btn" onclick="setCameraView('front')">🎯 Đầu Phun (Front)</button>
                <button class="action-btn" onclick="setCameraView('left')">⬅️ Cạnh Trái (Left)</button>
                <button class="action-btn" onclick="setCameraView('right')">➡️ Cạnh Phải (Right)</button>
                <button class="action-btn" onclick="setCameraView('rear')">🔙 Đuôi Súng (Rear)</button>
                <button class="action-btn" id="btnResetCam">🎯 Đặt Lại Camera</button>
            </div>

            <div class="slider-group" style="margin-top: 14px;">
                <div class="slider-label">
                    <span>Góc Mở Nắp Part 14:</span>
                    <span id="hatchAngleVal">0°</span>
                </div>
                <input type="range" id="hatchSlider" min="0" max="85" value="0" oninput="onHatchSlider(this.value)">
            </div>

            <div class="slider-group">
                <div class="slider-label">
                    <span>Tách nổ linh kiện (Explode):</span>
                    <span id="explodeVal">0%</span>
                </div>
                <input type="range" id="explodeSlider" min="0" max="100" value="0">
            </div>

            <div class="panel-section-title" style="margin-top: 14px;">
                <span>DANH SÁCH 24 CHI TIẾT MASTER</span>
            </div>
            <div class="part-list" id="partList"></div>
        </div>

        <!-- INSPECTOR PANEL -->
        <div id="inspectorPanel">
            <div class="panel-section-title">THÔNG SỐ CHI TIẾT CAD</div>
            <div class="inspector-title" id="inspTitle">Súng Phun Nano Master V9 Pro</div>
            <div class="inspector-desc" id="inspDesc">Chọn một chi tiết bất kỳ trên mô hình 3D hoặc từ danh sách bên trái để kiểm tra kết cấu, bệ đỡ, rãnh trượt và chức năng.</div>
            <div class="inspector-meta" id="inspMeta">
                <div class="meta-tag">Trạng thái: <strong>Khớp 100% Sáng chế</strong></div>
                <div class="meta-tag">Cơ chế nạp: <strong>Drop-in Chữ U</strong></div>
                <div class="meta-tag">Cổng code: <strong>Type-C ngoài báng</strong></div>
                <div class="meta-tag">Tiếp xúc: <strong>Giắc đồng kẹp +7kV</strong></div>
            </div>
        </div>

        <!-- ANIMATION BANNER -->
        <div id="swapBanner">
            <div class="swap-step-text" id="swapStepText">Đang mở nắp Part 14...</div>
            <div class="swap-progress">
                <div class="swap-progress-bar" id="swapProgressBar"></div>
            </div>
        </div>
    </div>

    <!-- TAB 2: CƠ CẤU THAY BƠM NANO -->
    <div id="tab-mechanism" class="tab-pane">
        <div class="doc-container">
            <div class="doc-card">
                <div class="doc-title">🧪 KIẾN TRÚC CƠ CẤU THAY BƠM NANO 3 GIÂY (QUICK-CHANGE SYSTEM V9)</div>
                <p>Khắc phục triệt để hiện tượng nắp mở quá ngắn làm kẹt cần pittong và các khớp gá lắp lơ lửng, V9 Pro thiết kế lại 100% khoang nòng súng theo chuẩn công nghiệp:</p>
                
                <div class="info-grid">
                    <div class="info-box">
                        <h3>1. Cửa Sổ & Nắp Mở Nhanh Toàn Chiều Dài (X = 93 .. 292mm)</h3>
                        <ul>
                            <li><strong>Mở trọn vẹn 199mm:</strong> Phủ toàn bộ hành trình từ vị trí lùi hết của con trượt Part 7 (X = 104mm) tới tận gá đầu kim (X = 292mm).</li>
                            <li><strong>Không vướng nóc:</strong> Tuyệt đối không còn bất kỳ đoạn mái đặc nào bên trên. Xy-lanh 20ml kèm cần pittong kéo dài được nhấc/thả thẳng đứng 100% từ trên xuống mà không cần phải xỏ xiên hay luồn lách.</li>
                            <li><strong>Bản lề xoay 85°:</strong> Đuôi nắp tích hợp 2 chốt xoay phi 3.0mm ăn vào lỗ cối tại (X=104, Y=50) của vỏ Part 1 & Part 2, mở lật mượt mà như nắp máy bơm y tế cao cấp.</li>
                            <li><strong>Khóa 4 nam châm N52:</strong> Lực hít 1.2kg giữ nắp đóng chặt tuyệt đối, có gờ mở ngón tay khía rãnh tiện lợi ở đầu nắp.</li>
                        </ul>
                    </div>

                    <div class="info-box">
                        <h3>2. Con Trượt Part 7: Rãnh Ngàm Chữ T Vát Mép Tự Định Tâm</h3>
                        <ul>
                            <li><strong>Máng chữ U hở mặt trên:</strong> Rãnh đón thân cần pittong phi 10.4mm và rãnh đón đĩa đuôi phi 24.4mm dày 3.8mm.</li>
                            <li><strong>Vát phễu 45 độ:</strong> Khi thả ống tiêm xuống, đĩa đuôi tự động trượt lọt khít vào rãnh chữ T.</li>
                            <li><strong>Khóa cứng phương đẩy/kéo:</strong> Khi động cơ bước quay thuận đẩy thuốc hoặc quay ngược rút cần về, đĩa đuôi được ngàm giữ chặt không rơ lắc.</li>
                        </ul>
                    </div>

                    <div class="info-box">
                        <h3>3. Giá Đỡ Xy-Lanh Part 8: Khóa Tai Bích Chống Trôi</h3>
                        <ul>
                            <li><strong>Máng đỡ bán nguyệt R = 8.8mm:</strong> Ôm khít 180 độ nửa dưới thân xy-lanh 20ml y tế.</li>
                            <li><strong>Rãnh khóa tai bích (Flange Slot):</strong> Rộng 3.6mm, bán kính 15.5mm vát phễu đón 2 cánh tai bích xy-lanh sập vào rãnh.</li>
                            <li><strong>Chống trôi tuyệt đối:</strong> Giữ xy-lanh đứng im vững chãi trước lực nén pittong lên đến 50N của động cơ bước.</li>
                            <li><strong>Vòm tì nắp Part 14:</strong> Khi đậy nắp, vòm trong tì xuống ép chặt thân xy-lanh, triệt tiêu mọi rung động trong quá trình phun.</li>
                        </ul>
                    </div>

                    <div class="info-box">
                        <h3>4. Giắc Kẹp Đồng Cao Áp Part 15: Tự Gài Kim Phun (Auto-Docking)</h3>
                        <ul>
                            <li><strong>Ngàm kẹp chữ V đàn hồi:</strong> Chế tạo bằng đồng phốt-pho đàn hồi cao, gồm 2 lá kẹp uốn cong tạo miệng phễu chữ V ở đỉnh.</li>
                            <li><strong>Tiếp xúc tự động (Zero-Insertion):</strong> Khi thả kim tiêm (phi 0.8mm) từ trên xuống, thân kim lọt vào giữa 2 lá kẹp, ngàm tự ôm siết lấy thân kim.</li>
                            <li><strong>Truyền điện thế +7kV an toàn:</strong> Diện tích tiếp xúc lớn, điện trở cực thấp, triệt tiêu tia lửa điện vi mô.</li>
                            <li><strong>Tháo lắp 0 giây:</strong> Khi thay xy-lanh, chỉ cần nhấc thẳng ống tiêm lên, kim tự rút khỏi ngàm kẹp. Không cần vặn ốc, không cần kẹp cá sấu thô sơ!</li>
                        </ul>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- TAB 3: SƠ ĐỒ ĐIỆN & CỔNG TYPE-C -->
    <div id="tab-wiring" class="tab-pane">
        <div class="doc-container">
            <div class="doc-card">
                <div class="doc-title">⚡ SƠ ĐỒ NỐI DÂY ĐIỆN V9 PRO & CỔNG NẠP CODE USB TYPE-C NGOÀI BÁNG</div>
                <div class="info-grid">
                    <div class="info-box">
                        <h3>1. Cổng Nạp Code USB Type-C Trực Tiếp Ngoài Báng</h3>
                        <p><strong>Khắc phục lỗi cũ:</strong> Trước đây Arduino Nano đặt dọc cắm đầu xuống mạch Buck, cổng USB bị bít kín bên trong báng súng không thể nạp code.</p>
                        <p><strong>Cải tiến V9 Pro:</strong></p>
                        <ul>
                            <li>Arduino Nano đặt nằm ngang tại tầng giữa báng súng (Y = -42mm).</li>
                            <li>Cổng USB Type-C quay thẳng ra phía sau gáy báng súng tại X = 6.5mm.</li>
                            <li>Thân vỏ Part 1 & Part 2 khoét sẵn cửa sổ Type-C 11.0 x 7.0mm. Người dùng cắm trực tiếp cáp Type-C từ ngoài để nạp code và điều chỉnh thông số mà <strong>KHÔNG CẦN THÁO SÚNG!</strong></li>
                        </ul>
                    </div>

                    <div class="info-box">
                        <h3>2. Nâng Cao Mạch Hạ Áp Buck 5V & Bệ Đỡ Chống Lơ Lửng</h3>
                        <p><strong>Khắc phục lỗi cũ:</strong> Mạch Buck nằm chạm chân jack nguồn DC đáy súng gây nguy cơ chập cháy; các bo mạch bị lơ lửng không có gá đỡ.</p>
                        <p><strong>Cải tiến V9 Pro:</strong></p>
                        <ul>
                            <li>Mạch Buck 5V nâng lên cao độ Y = -58mm (nằm ngay dưới Arduino Nano, cách chân jack đáy 14mm thông thoáng).</li>
                            <li>Bệ đỡ Mạch Buck đúc liền từ thành vỏ (Z = &plusmn;19mm) đỡ mép PCB tại Y = -61.5mm kèm gờ chặn trước sau.</li>
                            <li>Rãnh trượt Arduino Nano kẹp mép PCB tại Y = -42.3mm.</li>
                            <li>Bệ đỡ đáy khoang đuôi cho Module 7kV và gờ standoff cho Driver A4988: <strong>HẾT 100% HIỆN TƯỢNG LƠ LỬNG!</strong></li>
                        </ul>
                    </div>
                </div>

                <table class="data-table">
                    <thead>
                        <tr>
                            <th>Khối Linh Kiện</th>
                            <th>Nguồn Cấp</th>
                            <th>Tín Hiệu / Điều Khiển</th>
                            <th>Vị Trí Trong Súng</th>
                            <th>Giải Pháp DFM Đúc Liền Vỏ</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td><strong>Jack DC & Công Tắc KCD1</strong></td>
                            <td>Adapter 12V-3A</td>
                            <td>Bật/Tắt nguồn tổng 12V</td>
                            <td>Mặt đáy Baseplate (Y = -88mm)</td>
                            <td>Ren siết M8 & gá snap-fit trên Part 24</td>
                        </tr>
                        <tr>
                            <td><strong>Mạch Buck DC-DC 5V</strong></td>
                            <td>IN: 12V từ KCD1</td>
                            <td>OUT: 5.0V sạch cấp Nano & Logic</td>
                            <td>Đáy báng súng (Y = -58mm)</td>
                            <td>2 bệ đỡ đúc liền Part 1 & Part 2</td>
                        </tr>
                        <tr>
                            <td><strong>Arduino Nano Type-C</strong></td>
                            <td>5V từ Buck vào chân 5V</td>
                            <td>Điều khiển STEP/DIR, Đọc Pot A0, Cò D2</td>
                            <td>Tầng giữa báng súng (Y = -42mm)</td>
                            <td>2 rãnh trượt đúc liền thành vỏ Part 1 & 2</td>
                        </tr>
                        <tr>
                            <td><strong>Chiết Áp Bánh Xe B10K</strong></td>
                            <td>5V & GND từ Nano</td>
                            <td>Chân giữa nối Analog A0 Nano</td>
                            <td>Cổ báng súng (X = 61..75, Y = 2..14mm)</td>
                            <td>Ổ trục khía rãnh nhô 4.0mm ra ngoài</td>
                        </tr>
                        <tr>
                            <td><strong>Cò Bóp & Omron SS-5GL</strong></td>
                            <td>GND</td>
                            <td>Chân NO nối Digital D2 (Ngắt ngoài)</td>
                            <td>Cổ súng (X = 41..60, Y = -18..-8mm)</td>
                            <td>Trụ xoay cò phi 3mm & bệ 2 chốt định vị M2</td>
                        </tr>
                        <tr>
                            <td><strong>Driver Động Cơ A4988</strong></td>
                            <td>VMOT: 12V; VDD: 5V</td>
                            <td>STEP nối D3, DIR nối D4, EN nối D5</td>
                            <td>Khoang đuôi tầng trên (Y = 30..38mm)</td>
                            <td>Gờ đỡ standoff & 3 khe tản nhiệt mang cá</td>
                        </tr>
                        <tr>
                            <td><strong>Module Cao Áp 7kV</strong></td>
                            <td>12V qua Transistor kích</td>
                            <td>(+) ra Giắc Part 15; (-) ra Vòng cực âm</td>
                            <td>Khoang đuôi tầng dưới (Y = 4..24mm)</td>
                            <td>Bệ đáy đúc liền, cách ly hoàn toàn vi xử lý</td>
                        </tr>
                        <tr>
                            <td><strong>Giắc Kẹp Cao Áp Part 15</strong></td>
                            <td>+7kV từ Module Cao Áp</td>
                            <td>Tự ngậm thân kim tiêm Inox phi 0.8mm</td>
                            <td>Gá đầu kim Part 10 (X = 277mm)</td>
                            <td>Hốc cài dạng ngàm V kẹp đàn hồi tự gài</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <!-- TAB 4: DANH MỤC VẬT TƯ BOM -->
    <div id="tab-bom" class="tab-pane">
        <div class="doc-container">
            <div class="doc-card">
                <div class="doc-title">📋 BẢNG DANH MỤC VẬT TƯ BOM (BILL OF MATERIALS) - 24 CHI TIẾT MASTER V9 PRO</div>
                <table class="data-table">
                    <thead>
                        <tr>
                            <th>STT</th>
                            <th>Mã Chi Tiết</th>
                            <th>Tên Chi Tiết / Quy Cách</th>
                            <th>Số Lượng</th>
                            <th>Vật Liệu Khuyến Nghị</th>
                            <th>Chức Năng & Vị Trí DFM</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr><td>01</td><td>Part 01</td><td>Vỏ Súng Mặt Trên (Z > 0)</td><td>1</td><td>Nhựa PETG / ABS</td><td>Nửa vỏ phải, tích hợp Trigger Guard, cửa sổ thay bơm 165mm, bệ đỡ linh kiện</td></tr>
                        <tr><td>02</td><td>Part 02</td><td>Vỏ Súng Mặt Dưới (Z < 0)</td><td>1</td><td>Nhựa PETG / ABS</td><td>Khung bệ máy chịu lực, rãnh trượt Arduino, bệ Buck 5V, bệ bắt vi công tắc Omron</td></tr>
                        <tr><td>03</td><td>Part 03</td><td>Động Cơ Bước NEMA 17 (17HS4401)</td><td>1</td><td>Kim loại / Nam châm</td><td>Nguồn lực đẩy pittong, khoang đuôi riêng biệt cách nhiệt</td></tr>
                        <tr><td>04</td><td>Part 04</td><td>Khớp Nối Mềm D19L25 (5mm x 8mm)</td><td>1</td><td>Hợp kim nhôm</td><td>Triệt tiêu lệch tâm giữa NEMA 17 và trục vít me T8</td></tr>
                        <tr><td>05</td><td>Part 05</td><td>Trục Vít Me T8 Bước 2mm (Dài 180mm)</td><td>1</td><td>Thép Inox 304</td><td>Biến chuyển động quay thành tịnh tiến đẩy pittong</td></tr>
                        <tr><td>06</td><td>Part 06</td><td>Đai Ốc Đồng T8 Bước 2mm</td><td>1</td><td>Đồng thau chống mài mòn</td><td>Bắt chặt vào con trượt Part 7 truyền lực đẩy</td></tr>
                        <tr><td>07</td><td>Part 07</td><td>Con Trượt Pittong Rãnh Chữ T Vát Mép</td><td>1</td><td>Nhựa PETG / Nylon</td><td>Trượt trên 2 ray phi 5mm, máng chữ T đón đĩa đuôi cần pittong thả thẳng đứng</td></tr>
                        <tr><td>08</td><td>Part 08</td><td>Giá Đỡ Xy-Lanh & Khóa Tai Bích (Part 9)</td><td>1</td><td>Nhựa PETG / Nylon</td><td>Máng chữ U R=8.8mm, rãnh khóa tai bích 3.6mm chống trôi xy lanh</td></tr>
                        <tr><td>09</td><td>Part 09</td><td>Gá Đầu Kim Inox & Ổ Giắc Cao Áp (Part 10)</td><td>1</td><td>Nhựa PETG / POM</td><td>Máng đỡ côn Luer, tích hợp ổ cài giắc kẹp lá đồng cao áp Part 15</td></tr>
                        <tr><td>10</td><td>Part 10</td><td>Đầu Súng Cách Điện Côn 6 Cấp (Part 11)</td><td>1</td><td>Nhựa PTFE / POM / PETG</td><td>Tăng chiều dài đường rò cách điện 7kV an toàn tuyệt đối</td></tr>
                        <tr><td>11</td><td>Part 11</td><td>Vòng Bản Cực Âm Faraday Lens (Part 11B)</td><td>1</td><td>Đồng thau / Inox</td><td>Thấu kính tĩnh điện cực âm hội tụ chùm tia nano bắn thẳng đích</td></tr>
                        <tr><td>12</td><td>Part 12</td><td>Thân Xy-Lanh Y Tế 20ml Luer-Lock</td><td>1</td><td>Polypropylene (PP Y tế)</td><td>Ống tiêm chuẩn y tế thả lọt máng Part 8 trong 1 giây</td></tr>
                        <tr><td>13</td><td>Part 13</td><td>Cần Đẩy Pittong & Đĩa Khóa</td><td>1</td><td>Polypropylene + Ron cao su</td><td>Cán pittong có đĩa đuôi thả lọt vào ngàm chữ T con trượt Part 7</td></tr>
                        <tr><td>14</td><td>Part 14</td><td>Nắp Mở Nhanh Toàn Chiều Dài (163mm)</td><td>1</td><td>Nhựa PETG / ABS</td><td>Bản lề xoay 85 độ, gờ mở ngón tay, 4 nam châm N52, vòm tì ép chặt xy-lanh</td></tr>
                        <tr><td>15</td><td>Part 15</td><td>Giắc Kẹp Đồng Cao Áp Đàn Hồi Tự Gài</td><td>1</td><td>Đồng phốt-pho mạ vàng/thiếc</td><td>Ngàm V tự ngậm thân kim tiêm phi 0.8mm, dẫn +7kV an toàn</td></tr>
                        <tr><td>16</td><td>Part 16</td><td>Module Cao Áp 7kV Đúc Kín Epoxy</td><td>1</td><td>Epoxy đúc khối</td><td>Nguồn cao áp tĩnh điện 7kV đặt trên bệ đáy khoang đuôi</td></tr>
                        <tr><td>17</td><td>Part 17</td><td>Driver Động Cơ Bước A4988 + Heatsink</td><td>1</td><td>PCB + Nhôm bạc</td><td>Điều khiển bước vi bước 1/16, đặt trên bệ tầng trên đối lưu gió</td></tr>
                        <tr><td>18</td><td>Part 18</td><td>Arduino Nano V3 ATmega328P (Type-C)</td><td>1</td><td>Bo mạch PCB SMD</td><td>Bộ điều khiển trung tâm, nằm ngang, cổng Type-C quay ra ngoài gáy</td></tr>
                        <tr><td>19</td><td>Part 19</td><td>Mạch Hạ Áp Buck DC-DC 5V-3A (MP1584)</td><td>1</td><td>Bo mạch PCB SMD</td><td>Hạ 12V xuống 5V sạch, nâng lên Y = -58mm ngay dưới Arduino</td></tr>
                        <tr><td>20</td><td>Part 20</td><td>Cò Bóp Phun Nano & Lò Xo Hồi Vị</td><td>1</td><td>Nhựa PETG / ABS</td><td>Cò bóp ngón trỏ công thái học, tác động vi công tắc Omron SS-5GL</td></tr>
                        <tr><td>21</td><td>Part 21</td><td>Chiết Áp Bánh Xe B10K 10kΩ</td><td>1</td><td>Nhựa + Kim loại</td><td>Núm xoay khía nhám nhô 4.0mm ra ngoài cổ súng vi chỉnh tốc độ</td></tr>
                        <tr><td>22</td><td>Part 22</td><td>Công Tắc Bập Bênh KCD1 Đỏ (6A/250V)</td><td>1</td><td>Nhựa chống cháy + Đồng</td><td>Bật/tắt nguồn 12V chính tại mặt đáy Baseplate</td></tr>
                        <tr><td>23</td><td>Part 23</td><td>Jack Cắm Nguồn DC 12V Ren M8 (5.5x2.1mm)</td><td>1</td><td>Kim loại mạ Niken</td><td>Cổng cắm nguồn adapter 12V công nghiệp tại mặt đáy</td></tr>
                        <tr><td>24</td><td>Part 24</td><td>Nắp Đế Đáy Phẳng Baseplate</td><td>1</td><td>Nhựa PETG / ABS</td><td>Đế phẳng bắt 4 vít M2.5, giúp súng đứng thẳng 90 độ vững chãi trên bàn</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <!-- THREE.JS ENGINE SCRIPT -->
    <script>
        const partsData = {json.dumps(parts_js)};

        const container = document.getElementById('canvas-container');
        const scene = new THREE.Scene();
        scene.fog = new THREE.FogExp2(0x0f172a, 0.0018);

        const camera = new THREE.PerspectiveCamera(45, window.innerWidth / (window.innerHeight - 48), 1, 1500);
        camera.position.set(220, 120, 320);

        const renderer = new THREE.WebGLRenderer({{ antialias: true, alpha: true }});
        renderer.setPixelRatio(window.devicePixelRatio);
        renderer.setSize(window.innerWidth, window.innerHeight - 48);
        renderer.shadowMap.enabled = true;
        renderer.shadowMap.type = THREE.PCFSoftShadowMap;
        renderer.toneMapping = THREE.ACESFilmicToneMapping;
        renderer.toneMappingExposure = 1.15;
        container.appendChild(renderer.domElement);

        const controls = new THREE.OrbitControls(camera, renderer.domElement);
        controls.enableDamping = true;
        controls.dampingFactor = 0.06;
        controls.target.set(160, 0, 0);
        // Cho phép xoay 360 độ tự do toàn không gian, kể cả lộn xuống đáy để soi nắp đáy, công tắc, giắc sạc
        controls.maxPolarAngle = Math.PI;
        controls.minPolarAngle = 0;

        // Lighting System
        const ambientLight = new THREE.AmbientLight(0xffffff, 0.75);
        scene.add(ambientLight);

        const dirLight1 = new THREE.DirectionalLight(0x38bdf8, 1.2);
        dirLight1.position.set(200, 300, 200);
        dirLight1.castShadow = true;
        scene.add(dirLight1);

        const dirLight2 = new THREE.DirectionalLight(0xf59e0b, 0.6);
        dirLight2.position.set(-150, -100, -150);
        scene.add(dirLight2);

        // Đèn chiếu hắt từ đáy lên để thấy rõ công tắc, chiết áp và cổng nạp Type-C
        const bottomLight = new THREE.DirectionalLight(0xffffff, 0.5);
        bottomLight.position.set(25, -200, 0);
        scene.add(bottomLight);

        const gridHelper = new THREE.GridHelper(600, 40, 0x0284c7, 0x1e293b);
        gridHelper.position.set(160, -110, 0);
        scene.add(gridHelper);

        const meshMap = {{}};
        const origPosMap = {{}};
        const origColors = {{}};
        let selectedPartName = null;

        // Special Animation Pivot for Part 14 Hatch (Trục bản lề xoay tại X = 104.0, Y = 50.0)
        let hatchPivot = new THREE.Group();
        hatchPivot.position.set(104.0, 50.0, 0.0);
        scene.add(hatchPivot);

        const partListEl = document.getElementById('partList');

        // Build Meshes from STL data
        Object.keys(partsData).forEach(name => {{
            const p = partsData[name];
            const geom = new THREE.BufferGeometry();
            
            const positions = [];
            for (let i = 0; i < p.faces.length; i++) {{
                const f = p.faces[i];
                for (let j = 0; j < 3; j++) {{
                    const v = p.vertices[f[j]];
                    positions.push(v[0], v[1], v[2]);
                }}
            }}
            geom.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
            geom.computeVertexNormals();

            let mat;
            if (p.opacity < 1.0) {{
                mat = new THREE.MeshPhysicalMaterial({{
                    color: new THREE.Color(p.color),
                    transparent: true,
                    opacity: p.opacity,
                    roughness: 0.15,
                    transmission: 0.7,
                    thickness: 1.2,
                    ior: 1.45,
                    side: THREE.DoubleSide
                }});
            }} else {{
                mat = new THREE.MeshStandardMaterial({{
                    color: new THREE.Color(p.color),
                    roughness: 0.4,
                    metalness: (name.includes('Dong') || name.includes('Jack') || name.includes('Inox') || name.includes('La_Dong')) ? 0.7 : 0.15,
                    side: THREE.DoubleSide
                }});
            }}

            const mesh = new THREE.Mesh(geom, mat);
            mesh.name = name;
            mesh.visible = p.default_visible;
            mesh.castShadow = (p.opacity >= 0.8);
            mesh.receiveShadow = true;

            // Handle Part 14 under Hinge Pivot (Dịch chuyển tâm về đúng trục bản lề X = 104.0, Y = 50.0)
            if (name === '14_Nap_Mo_Nhanh_Xy_Lanh') {{
                geom.translate(-104.0, -50.0, 0.0);
                hatchPivot.add(mesh);
            }} else {{
                scene.add(mesh);
            }}

            meshMap[name] = mesh;
            origPosMap[name] = [0, 0, 0];
            origColors[name] = p.color;

            // Add UI list item
            const item = document.createElement('div');
            item.className = 'part-item' + (p.default_visible ? '' : ' hidden');
            item.id = 'partItem_' + name;
            item.innerHTML = `
                <div style="display:flex; align-items:center;" onclick="selectPart('${{name}}')">
                    <span class="part-color-dot" style="background:${{p.color}}"></span>
                    <span>${{p.label.split(' ')[0]}} ${{p.label.split(' ')[1]}}</span>
                </div>
                <span class="eye-toggle ${{p.default_visible ? '' : 'hidden'}}" onclick="togglePartVisibility('${{name}}', event)">${{p.default_visible ? '👁️' : '🕶️'}}</span>
            `;
            partListEl.appendChild(item);
        }});

        function selectPart(name) {{
            selectedPartName = name;
            document.querySelectorAll('.part-item').forEach(el => el.classList.remove('active'));
            const el = document.getElementById('partItem_' + name);
            if (el) el.classList.add('active');

            const p = partsData[name];
            if (!p) return;

            document.getElementById('inspTitle').innerText = p.label;
            document.getElementById('inspDesc').innerText = p.desc;

            // Highlight selected part
            Object.keys(meshMap).forEach(k => {{
                const m = meshMap[k];
                if (k === name) {{
                    m.material.emissive = new THREE.Color(0x38bdf8);
                    m.material.emissiveIntensity = 0.45;
                }} else {{
                    m.material.emissive = new THREE.Color(0x000000);
                    m.material.emissiveIntensity = 0.0;
                }}
            }});
        }}

        function togglePartVisibility(name, event) {{
            if (event) event.stopPropagation();
            const mesh = meshMap[name];
            if (!mesh) return;
            mesh.visible = !mesh.visible;

            const item = document.getElementById('partItem_' + name);
            const eye = item.querySelector('.eye-toggle');
            if (mesh.visible) {{
                eye.innerText = '👁️';
                eye.classList.remove('hidden');
                item.classList.remove('hidden');
            }} else {{
                eye.innerText = '🕶️';
                eye.classList.add('hidden');
                item.classList.add('hidden');
            }}
        }}

        // Tab Switching
        function switchTab(tabId) {{
            document.querySelectorAll('.tab-pane').forEach(el => el.classList.remove('active'));
            document.querySelectorAll('.nav-tab-btn').forEach(el => el.classList.remove('active'));

            document.getElementById(tabId).classList.add('active');
            const btns = document.querySelectorAll('.nav-tab-btn');
            if (tabId === 'tab-3d') btns[0].classList.add('active');
            if (tabId === 'tab-mechanism') btns[1].classList.add('active');
            if (tabId === 'tab-wiring') btns[2].classList.add('active');
            if (tabId === 'tab-bom') btns[3].classList.add('active');
        }}

        // Explode Slider
        const explodeSlider = document.getElementById('explodeSlider');
        explodeSlider.addEventListener('input', (e) => {{
            const val = parseFloat(e.target.value) / 100.0;
            document.getElementById('explodeVal').innerText = Math.round(val * 100) + '%';

            Object.keys(partsData).forEach(name => {{
                if (name === '14_Nap_Mo_Nhanh_Xy_Lanh') return; // Handled by pivot
                const p = partsData[name];
                const mesh = meshMap[name];
                if (mesh && p.explode) {{
                    mesh.position.x = p.explode[0] * val;
                    mesh.position.y = p.explode[1] * val;
                    mesh.position.z = p.explode[2] * val;
                }}
            }});
        }});

        // Hatch Manual Slider
        let targetHatchAngle = 0;
        function onHatchSlider(valDeg) {{
            targetHatchAngle = (parseFloat(valDeg) * Math.PI / 180.0);
            document.getElementById('hatchAngleVal').innerText = valDeg + '°';
            hatchPivot.rotation.z = targetHatchAngle;
        }}

        let isHatchOpen = false;
        function toggleHatch() {{
            isHatchOpen = !isHatchOpen;
            const targetDeg = isHatchOpen ? 80 : 0;
            document.getElementById('hatchSlider').value = targetDeg;
            onHatchSlider(targetDeg);
            const btn = document.getElementById('btnToggleHatch');
            btn.classList.toggle('active', isHatchOpen);
            btn.innerText = isHatchOpen ? '🚪 Đóng Nắp Part 14' : '🚪 Mở Nắp Part 14';
        }}

        // Toggle Shell Part 1
        const btnToggleShell = document.getElementById('btnToggleShell');
        btnToggleShell.addEventListener('click', () => {{
            const p1 = meshMap['01_Vo_Mat_Tren_Part1'];
            if (!p1) return;
            p1.visible = !p1.visible;
            btnToggleShell.classList.toggle('active', p1.visible);
            btnToggleShell.innerText = p1.visible ? '👁️ Đóng Vỏ Part 1' : '👁️ Mở Nửa Vỏ Part 1';
            const eye = document.getElementById('partItem_01_Vo_Mat_Tren_Part1').querySelector('.eye-toggle');
            eye.innerText = p1.visible ? '👁️' : '🕶️';
        }});

        // X-Ray Mode
        let isXRay = false;
        const btnXRay = document.getElementById('btnXRay');
        btnXRay.addEventListener('click', () => {{
            isXRay = !isXRay;
            btnXRay.classList.toggle('active', isXRay);
            
            const p1 = meshMap['01_Vo_Mat_Tren_Part1'];
            const p2 = meshMap['02_Vo_Mat_Duoi_Part2'];
            if (p1 && p2) {{
                if (isXRay) {{
                    p1.visible = true;
                    p1.material.opacity = 0.12;
                    p2.material.opacity = 0.18;
                }} else {{
                    p1.visible = false;
                    p1.material.opacity = 0.22;
                    p2.material.opacity = 0.35;
                }}
            }}
        }});

        // Reset Camera
        document.getElementById('btnResetCam').addEventListener('click', () => {{
            camera.position.set(220, 120, 320);
            controls.target.set(160, 0, 0);
            controls.update();
        }});

        // Bật / Tắt lưới tọa độ nền
        function toggleGrid() {{
            gridHelper.visible = !gridHelper.visible;
            const btn = document.getElementById('btnToggleGrid');
            if (btn) btn.classList.toggle('active', gridHelper.visible);
        }}

        // Hệ thống chuyển đổi các góc nhìn camera tiêu chuẩn
        function setCameraView(view) {{
            if (view === 'bottom') {{
                // Nhìn trực diện từ dưới đáy súng lên: soi rõ tấm đáy Part 24, công tắc KCD1, giắc DC 12V, cổng nạp Type-C
                camera.position.set(25, -230, 25);
                controls.target.set(25, -60, 0);
            }} else if (view === 'top') {{
                // Nhìn thẳng đứng từ trên xuống: soi rõ khoang cửa sổ mở nắp X = 93..292mm
                camera.position.set(160, 300, 0.1);
                controls.target.set(160, 20, 0);
            }} else if (view === 'iso') {{
                camera.position.set(220, 120, 320);
                controls.target.set(160, 0, 0);
            }} else if (view === 'front') {{
                // Nhìn từ đầu phun nano
                camera.position.set(460, 38, 0);
                controls.target.set(290, 38, 0);
            }} else if (view === 'rear') {{
                // Nhìn từ đuôi súng (khoang động cơ NEMA 17)
                camera.position.set(-130, 14, 0);
                controls.target.set(50, 14, 0);
            }} else if (view === 'left') {{
                camera.position.set(160, 0, 360);
                controls.target.set(160, 0, 0);
            }} else if (view === 'right') {{
                camera.position.set(160, 0, -360);
                controls.target.set(160, 0, 0);
            }}
            controls.update();
        }}

        // Focus Views
        function focusView(target) {{
            if (target === 'handle') {{
                // Focus on Grip & Electronics (Arduino, Buck 5V, USB-C Cutout, Shelves)
                camera.position.set(-20, -35, 140);
                controls.target.set(25, -45, 0);
                selectPart('18_Arduino_Nano');
            }} else if (target === 'hatch') {{
                // Focus on Quick-Release Syringe Bay & U-Cradles
                camera.position.set(220, 110, 150);
                controls.target.set(225, 38, 0);
                selectPart('08_Gia_Do_Xy_Lanh_Part9');
            }} else if (target === 'needle') {{
                // Focus on HV Auto-Docking Spring Clip Part 15
                camera.position.set(275, 75, 70);
                controls.target.set(282, 38, 0);
                selectPart('15_La_Dong_Tiep_Xuc_Cao_Ap');
            }}
            controls.update();
        }}

        // =====================================================================
        // SYRINGE QUICK-SWAP 3D ANIMATION ENGINE (MÔ PHỎNG THAY BƠM NANO 3S)
        // =====================================================================
        let isSwapping = false;
        let swapStartTime = 0;
        const banner = document.getElementById('swapBanner');
        const bannerText = document.getElementById('swapStepText');
        const progressBar = document.getElementById('swapProgressBar');

        function startSyringeSwapAnimation() {{
            if (isSwapping) return;
            isSwapping = true;
            swapStartTime = performance.now();
            banner.classList.add('active');

            // Zoom camera to syringe bay
            camera.position.set(230, 110, 160);
            controls.target.set(220, 38, 0);
            controls.update();
        }}

        function updateSwapAnimation(now) {{
            if (!isSwapping) return;
            const elapsed = (now - swapStartTime) / 1000.0; // seconds
            const totalDuration = 4.8;

            const syringe = meshMap['12_Than_Xy_Lanh'];
            const plunger = meshMap['13_Can_Pittong'];

            if (elapsed < 1.0) {{
                // Phase 1: Open Part 14 Hatch Lid (0 -> 80 deg)
                const t = elapsed / 1.0;
                hatchPivot.rotation.z = t * (80.0 * Math.PI / 180.0);
                bannerText.innerText = 'Bước 1: Mở nắp bản lề Part 14 (lực hút nam châm N52 được nhả ra)...';
                progressBar.style.width = (t * 25) + '%';
            }} else if (elapsed < 2.2) {{
                // Phase 2: Lift old syringe up out of U-cradles (+55mm)
                const t = (elapsed - 1.0) / 1.2;
                const lift = t * 55.0;
                if (syringe) syringe.position.y = lift;
                if (plunger) plunger.position.y = lift;
                bannerText.innerText = 'Bước 2: Nhấc ống tiêm 20ml cũ thẳng đứng ra khỏi máng (tự tách khỏi giắc +7kV)...';
                progressBar.style.width = (25 + t * 25) + '%';
            }} else if (elapsed < 3.4) {{
                // Phase 3: Drop fresh syringe down into U-cradles & engage HV clip
                const t = (elapsed - 2.2) / 1.2;
                const drop = (1.0 - t) * 55.0;
                if (syringe) syringe.position.y = drop;
                if (plunger) plunger.position.y = drop;
                bannerText.innerText = 'Bước 3: Thả ống tiêm mới vào máng Part 8, tai bích khóa chặt, kim gài vào giắc +7kV...';
                progressBar.style.width = (50 + t * 25) + '%';
            }} else if (elapsed < 4.4) {{
                // Phase 4: Close Part 14 Hatch Lid (80 -> 0 deg)
                const t = (elapsed - 3.4) / 1.0;
                hatchPivot.rotation.z = (1.0 - t) * (80.0 * Math.PI / 180.0);
                bannerText.innerText = 'Bước 4: Đóng nắp Part 14, 4 nam châm N52 tự hít chặt, vòm trong tì khóa xy-lanh!';
                progressBar.style.width = (75 + t * 25) + '%';
            }} else {{
                // Done
                hatchPivot.rotation.z = 0;
                if (syringe) syringe.position.y = 0;
                if (plunger) plunger.position.y = 0;
                bannerText.innerText = '✅ Hoàn tất thay bơm nano trong 3 giây!';
                progressBar.style.width = '100%';
                setTimeout(() => {{
                    banner.classList.remove('active');
                    isSwapping = false;
                }}, 800);
            }}
        }}

        // Raycaster for 3D clicks
        const raycaster = new THREE.Raycaster();
        const mouse = new THREE.Vector2();
        window.addEventListener('pointerdown', (e) => {{
            if (e.clientY < 48) return;
            const rect = renderer.domElement.getBoundingClientRect();
            mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
            mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
            raycaster.setFromCamera(mouse, camera);

            const allMeshes = [];
            scene.traverse(child => {{
                if (child.isMesh && child.visible) allMeshes.push(child);
            }});

            const intersects = raycaster.intersectObjects(allMeshes, false);
            if (intersects.length > 0) {{
                const hit = intersects[0].object;
                if (hit && hit.name) {{
                    selectPart(hit.name);
                }}
            }}
        }});

        function onWindowResize() {{
            const w = window.innerWidth;
            const h = window.innerHeight - 48;
            camera.aspect = w / h;
            camera.updateProjectionMatrix();
            renderer.setSize(w, h);
        }}
        window.addEventListener('resize', onWindowResize);

        function animate(now) {{
            requestAnimationFrame(animate);
            updateSwapAnimation(now);
            controls.update();
            renderer.render(scene, camera);
        }}
        animate(performance.now());
    </script>
</body>
</html>
"""

with open(html_out_root, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"\n=======================================================================")
print(f"  HOÀN TẤT XUẤT BẢN THÀNH CÔNG HTML MASTER V9 PRO!")
print(f"  -> File gốc: {html_out_root} ({os.path.getsize(html_out_root):,} bytes)")
print(f"=======================================================================")

