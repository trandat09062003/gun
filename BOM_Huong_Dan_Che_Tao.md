# HƯỚNG DẪN CHẾ TẠO, SƠ ĐỒ NỐI DÂY & DANH MỤC VẬT TƯ (BOM) V9 PRO
## THIẾT BỊ PHUN SỢI NANO CAO ÁP CẦM TAY MASTER V9 PRO (ELECTROSPINNING GUN)
### THIẾT KẾ CÔNG NGHIỆP TỐI ƯU DFM - 100% CHUẨN TÀI LIỆU SÁNG CHẾ 18.11.2023 - 24 CHI TIẾT KỸ THUẬT TIÊU CHUẨN

Căn cứ tài liệu sáng chế gốc: `18.11.2023_-Súng-phun-v1.docx`

---

### 1. Kiến Trúc Cơ Khí Thay Bơm Nano 3 Giây (Quick-Change Syringe Architecture V9 Pro)

> [!IMPORTANT]
> **CÁC CẢI TIẾN CÔNG THÁI HỌC VÀ CƠ KHÍ MASTER V9 PRO MỚI NHẤT:**
> 1. **Nắp Mở Nhanh Tích Hợp 2 Cánh Mở Công Thái Học & Mỏ Bật Trước (Part 14)**:
>    - **2 Cánh mở nhô ra 2 bên ($Z = \pm 23.0\text{ mm}$)**: Tại đoạn đầu nắp ($X = 255 \dots 291.5\text{ mm}$), nắp mở rộng sang 2 bên nhô ra **$7.0\text{ mm}$ mỗi bên** so với thân súng ($Z = \pm 16.0\text{ mm}$).
>    - **Máng móc ngón tay vát lõm dưới cánh**: Mặt dưới của 2 cánh có rãnh vát lõm $3.0\text{ mm}$, ngón cái và ngón trỏ của người dùng dễ dàng lách vào móc lên cực kỳ bám tay.
>    - **Mỏ bật ngón cái phía trước ($X = 288 \dots 295\text{ mm}$)**: Đầu nắp vươn nhô về phía trước qua cổ đầu phun Part 11, cho phép đẩy ngón cái từ trước ra sau để bật mở nắp tức thì.
>    - **Bản lề xoay $85^\circ$ lật ngửa mượt mà**: Trục xoay tại $(X = 104.0\text{ mm}, Y = 50.0\text{ mm})$, đuôi bo tròn không cấn vào nóc vỏ hay vách động cơ.
>    - **Khóa 4 nam châm Neodymium N52**: Lực hút $1.2\text{ kg}$ giữ nắp đóng kín khít tuyệt đối khi phun.
>
> 2. **Vành Bảo Vệ Cò Siêu Rộng Rãi & Cò Bóp Công Thái Học Hoàn Hảo (Part 1, 2, 20)**:
>    - **Vành bảo vệ cò (Trigger Guard) mở rộng tối đa**: Vòm bảo vệ cò vươn dài ra trước từ $X = 62.0\text{ mm}$ đến $X = 126.0\text{ mm}$, cao $42.0\text{ mm}$ ($Y = 0.0 \dots -42.0\text{ mm}$), vách dày $5.4\text{ mm}$ đầm chắc, bo tròn mềm mại.
>    - **Khoảng lọt ngón tay thoải mái $28 \dots 35\text{ mm}$**: Khoảng hở phía trước mặt cò bóp đạt từ $28\text{ mm}$ đến $35\text{ mm}$, cho phép bất kỳ ngón tay người lớn nào (kể cả khi mang găng tay bảo hộ dày) luồn vào bấm cò nhẹ nhàng, không hề bị cấn hay chật chội.
>    - **Cò bóp to bản công nghiệp (Part 20)**: Bề dày cò đạt chuẩn **$12.0\text{ mm}$** ($Z \in [-6.0, +6.0\text{ mm}]$), chiều cao lưỡi cò **$32.0\text{ mm}$** ($Y \in [-38.0, -6.0\text{ mm}]$). Mặt trước lượn cong lõm $R \approx 42\text{ mm}$ ôm khít vân ngón tay, đuôi có mấu móc chặn chống tuột ngón, tích hợp 3 rãnh khía ma sát ngang theo trục Z.
>    - **Trục xoay $\varnothing 3.0\text{ mm}$ và Cam nhấn vi công tắc Omron SS-5GL**: Cần cam đuôi tác động dứt khoát vào cần gạt inox vi công tắc, phản hồi bấm "tách" cực kỳ đanh gọn và chắc chắn.
>
> 3. **Cửa Sổ Mở Toàn Chiều Dài 199mm & Không Còn Mái Đặc**:
>    - Cửa sổ mở từ $X = 93.0\text{ mm}$ đến $X = 292.0\text{ mm}$, toàn bộ khoang truyền động (khớp nối, vitme, đai ốc, con trượt, xy-lanh 20ml, cần pittong) lộ thiên 100%, nhấc thẳng xy-lanh ra ngoài theo phương thẳng đứng chỉ trong 1 giây!
>
> 4. **Đồng Tâm Động Cơ NEMA 17 & Khớp Nối Mềm**:
>    - Động cơ NEMA 17 đặt tại $Y = 14.0\text{ mm}$, trục $\varnothing 5\text{ mm}$ nằm trọn $100\%$ trong khớp nối mềm D19L25, triệt tiêu hoàn toàn hiện tượng thanh đen thò lơ lửng.

---

### 2. Bố Trí Bệ Đỡ Linh Kiện Tay Cầm & Cổng Nạp Code Type-C V9 Pro

| STT | Khối Linh Kiện | Vị Trí Trong Súng | Giải Pháp DFM Đúc Liền Vỏ V9 Pro (Hết 100% Lơ Lửng) |
|:---:|:---|:---|:---|
| **1** | **Mạch Buck 5V-3A (Part 19)** | **Tầng Đáy Báng Súng** ($Y = -58.0\text{ mm}$) | **NÂNG LÊN CAO ĐỘ $Y = -58.0\text{ mm}$** (cách chân jack DC đáy $14\text{ mm}$, nằm ngay dưới Arduino Nano). Nằm trên 2 bệ đỡ đúc liền thành vỏ ($Z = \pm 19\text{ mm}$) kèm gờ chặn trước sau chống xê dịch. |
| **2** | **Arduino Nano (Part 18)** | **Tầng Giữa Báng Súng** ($Y = -48.0 \dots -37.0\text{ mm}$) | **NẰM TRÊN MẠCH BUCK 5V**, trượt trong 2 rãnh kẹp mép PCB đúc liền trên vỏ Part 1 & Part 2. Cổng USB Type-C quay thẳng ra cửa sổ gáy báng súng: Cắm cáp nạp firmware trực tiếp từ ngoài mà **TUYỆT ĐỐI KHÔNG CẦN THÁO SÚNG**. |
| **3** | **Driver A4988 (Part 17)** | **Khoang Đuôi Tầng Trên** ($X = 14.0 \dots 34.4, Y = 30.0 \dots 45.3\text{ mm}$) | **TÁCH RỜI HOÀN TOÀN KHỎI ĐỘNG CƠ NEMA 17** (cách ly bởi vách ngăn $3.0\text{ mm}$). Đặt trên gờ standoff, heatsink nhôm bạc đối lưu nhiệt trực tiếp qua 3 khe tản nhiệt mang cá trên nóc súng. |
| **4** | **Module Cao Áp 7kV (Part 16)** | **Khoang Đuôi Tầng Dưới** ($X = 6.0 \dots 50.0, Y = 4.0 \dots 24.0\text{ mm}$) | Đặt trên bệ đáy dày $4.0\text{ mm}$, cách ly điện trường hoàn toàn khỏi cụm vi điều khiển ở báng súng. |
| **5** | **Cò Bóp (Part 20) & Vi Công Tắc Omron** | **Cổ Báng Súng** ($X = 41.0 \dots 85.1\text{ mm}, Y = -40.0 \dots 0.0\text{ mm}$) | Vi công tắc Omron định vị bằng 2 chốt cọc $\varnothing 2.2\text{ mm}$. Cò bóp xoay trên trục $\varnothing 3.0\text{ mm}$, vòm bảo vệ cò (Trigger Guard) mở rộng che chắn an toàn. |

---

### 3. Danh Mục Chi Tiết Chế Tạo (Bill of Materials - BOM 24 Chi Tiết Chuẩn V9 Pro)

| STT | Mã Part | Tên Chi Tiết Tiêu Chuẩn | SL | Vật Liệu / Quy Cách | Mô Tả Chức Năng Cơ Khí & Điện Tử |
|:---:|:---|:---|:---:|:---|:---|
| 01 | `Part_01` | Vỏ Súng Mặt Trên (Trigger Guard & Cửa Sổ) | 01 | Nhựa PETG / ABS In 3D | Nửa vỏ trên $Z > 0$, vòm cò công thái học, cửa sổ nạp mở rộng $199\text{ mm}$, lỗ cối bản lề tại (104, 50) |
| 02 | `Part_02` | Vỏ Súng Mặt Dưới (Khung Bệ) | 01 | Nhựa PETG / ABS In 3D | Khung bệ $Z < 0$, bệ đỡ Buck 5V, rãnh trượt Nano, bệ vi công tắc Omron, bệ đáy 7kV |
| 03 | `Part_03` | Động Cơ Bước NEMA 17 | 01 | 42x42x34mm, 1.8° | Momen 0.28 N.m, hạ đồng tâm $Y=14.0\text{ mm}$, 3 khe thoát nhiệt |
| 04 | `Part_04` | Khớp Nối Mềm D19L25 | 01 | Hợp kim nhôm | Lỗ trục $5\times 8\text{ mm}$, lò xo xoắn bù sai lệch tâm trục vít me |
| 05 | `Part_05` | Trục Vít Me T8 Bước 2mm | 01 | Inox 304, Dài 180mm | Ren T8 bước 2mm, tâm $Y=14.0\text{ mm}$, đùn thuốc êm ái |
| 06 | `Part_06` | Đai Ốc Đồng T8 | 01 | Đồng thau (Brass) | Bắt chặt vào con trượt Part 07, chống mài mòn rơ lỏng |
| 07 | `Part_07` | Con Trượt Pittong (Part 7) | 01 | Nhựa PETG / Nylon In 3D | Rãnh chữ T vát mép $45^\circ$ ngậm đĩa đuôi pittong, trượt trên 2 ray Inox $\varnothing 5\text{ mm}$ |
| 08 | `Part_08` | Giá Đỡ Xy-Lanh Máng Chữ U (Part 9) | 01 | Nhựa PETG / Nylon In 3D | Máng chữ U $R=8.8\text{ mm}$ + rãnh khóa tai bích $3.6\text{ mm}$ chống trôi xy-lanh |
| 09 | `Part_09` | Gá Đầu Kim Inox (Part 10) | 01 | Nhựa PETG / POM In 3D | Máng đỡ côn Luer, tích hợp ổ cài giắc kẹp lá đồng cao áp Part 15 |
| 10 | `Part_10` | Đầu Súng Cách Điện Côn 6 Bậc | 01 | Nhựa Teflon (PTFE) | Côn 6 bậc tăng chiều dài đường rò, cách ly an toàn 7kV |
| 11 | `Part_11` | Vòng Bản Cực Âm Faraday Lens | 01 | Đồng mạ niken | Thấu kính tĩnh điện hội tụ chùm tia sợi nano, chống bay tán xạ |
| 12 | `Part_12` | Thân Xy-Lanh Y Tế 20ml | 01 | Polypropylene y tế | Chứa dung dịch polymer, thả lọt máng Part 8 trong 1 giây |
| 13 | `Part_13` | Cần Đẩy Pittong & Đĩa Khóa | 01 | PP + Cao su Nitrile | Đĩa đuôi gài vào con trượt Part 7, ép thuốc đều ra đầu kim |
| 14 | `Part_14` | Nắp Mở Nhanh Có Cánh Mở 2 Bên & Mỏ Bật | 01 | Nhựa PETG / ABS In 3D | Dài 188.5mm, cánh mở vươn ra $Z=\pm 23.5\text{ mm}$, mỏ trước $X=296\text{ mm}$, bản lề xoay $85^\circ$ |
| 15 | `Part_15` | Giắc Kẹp Đồng Cao Áp Tự Gài | 01 | Đồng phốt-pho mạ vàng/thiếc | Ngàm V tự ngậm thân kim tiêm Inox $\varnothing 0.8\text{ mm}$, dẫn $+7\text{kV}$ an toàn |
| 16 | `Part_16` | Module Cao Áp 7kV | 01 | Khối đúc Epoxy | Khoang đuôi tầng dưới, cách ly điện trường hoàn toàn khỏi Arduino Nano |
| 17 | `Part_17` | Driver A4988 Kèm Tản Nhiệt | 01 | Bo mạch + Nhôm tản nhiệt | Khoang đuôi tầng trên, đối lưu khí qua 3 khe mang cá, cách nhiệt NEMA 17 |
| 18 | `Part_18` | Vi Điều Khiển Arduino Nano | 01 | ATmega328P / Type-C | Tầng giữa báng súng, cổng Type-C gáy báng nạp code trực tiếp từ ngoài |
| 19 | `Part_19` | Mạch Hạ Áp Buck DC-DC 5V | 01 | MP1584 / Mini Buck 3A | Nâng lên $Y = -58\text{ mm}$, hạ 12V xuống 5.0V sạch cấp lên Arduino Nano |
| 20 | `Part_20` | Cò Bóp Phun Nano Công Thái Học Mượt Mà | 01 | ABS In 3D / Đỏ Cam | Dày 12.0mm, cao 32.0mm, vòm cò mở rộng 42x42mm, lọt ngón tay 28-35mm, đường cong Bezier, 3 rãnh khía Z |
| 21 | `Part_21` | Chiết Áp Bánh Xe B10K | 01 | Chiết áp xoay 10kΩ | Bánh xe $\varnothing 20\text{ mm}$ nhô $4.0\text{ mm}$ qua cổ súng, vi chỉnh tốc độ 0.1-5.0 ml/h |
| 22 | `Part_22` | Công Tắc Bập Bênh KCD1 Đỏ | 01 | Nhựa PA66 / Đồng | Đóng ngắt nguồn 12V tổng ở mặt đáy Baseplate |
| 23 | `Part_23` | Jack Cắm Nguồn DC 12V Kim Loại | 01 | Đồng mạ niken ren M8 | Chuẩn 5.5x2.1mm đáy Baseplate, đai ốc siết chặt từ trong báng |
| 24 | `Part_24` | Nắp Đế Đáy Bằng (Baseplate 90°) | 01 | Nhựa PETG / ABS In 3D | Đế phẳng đáy báng bắt 4 vít M2.5, giúp súng đứng thẳng 90° trên bàn |

---

### 4. Hướng Dẫn Đổi Tên Chi Tiết Chuẩn 100% Trong SolidWorks

#### Cách 1: Đổi tên tự động ngay trên file Part đang mở (`geometry_0`) (Chỉ 1 Click)
1. Trong cửa sổ SolidWorks đang mở file `geometry_0`, vào menu **Tools > Macro > Run...**
2. Chọn file macro: [`code_generator/Doi_Ten_Bodies_Trong_Part_SolidWorks.vba`](file:///C:/Users/Public/Documents/Altium/08052026/Gun/code_generator/Doi_Ten_Bodies_Trong_Part_SolidWorks.vba)
3. Nhấn **Open**: Toàn bộ các Solid Bodies trong thư mục `Solid Bodies` sẽ được tự động đổi sang tên tiếng Việt chuẩn: `01_Vo_Mat_Tren_Part1`, `02_Vo_Mat_Duoi_Part2`, `03_Dong_Co_NEMA17`... đúng 100%!

#### Cách 2: Mở Cụm Lắp Ráp Assembly Đã Lưu
File lắp ráp SolidWorks Assembly và bản vẽ 2D đã được tạo và lưu trữ trực tiếp tại:
- Assembly: [`3D_Files/Sung_Phun_Nano_Master_Dong_Kin_Pro.SLDASM`](file:///C:/Users/Public/Documents/Altium/08052026/Gun/3D_Files/Sung_Phun_Nano_Master_Dong_Kin_Pro.SLDASM)
- Drawing 2D: [`3D_Files/Sung_Phun_Nano_Master_Dong_Kin_Pro.SLDDRW`](file:///C:/Users/Public/Documents/Altium/08052026/Gun/3D_Files/Sung_Phun_Nano_Master_Dong_Kin_Pro.SLDDRW)

---

### 5. Trải Nghiệm Trực Tiếp Trên File Mô Phỏng Độc Bản HTML V9 Pro
Toàn bộ mô hình 3D tương tác, tính năng mô phỏng thay bơm nano 3 giây bằng hoạt hình 3D, bóc tách linh kiện, kiểm tra bệ đỡ, sơ đồ nối dây và danh mục BOM đều được tích hợp hoàn chỉnh tại file duy nhất:
👉 [Sung_Phun_Nano_3D_Viewer_Pro.html](file:///C:/Users/Public/Documents/Altium/08052026/Gun/Sung_Phun_Nano_3D_Viewer_Pro.html)
*(Mở trực tiếp trên Chrome, Edge, Cốc Cốc, hỗ trợ xoay tự do $360^\circ$ và các nút chuyển góc nhìn Đáy, Đỉnh, Cạnh bên, Phối cảnh).*

