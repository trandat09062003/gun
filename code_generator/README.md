# DANH MỤC CÁC CÔNG CỤ TẠO MÔ HÌNH VÀ LỆNH TỰ ĐỘNG (CODE GENERATOR)

Thư mục này tập trung toàn bộ các mã nguồn Python, macro SolidWorks VBA và script tự động hóa dùng để sinh mô hình 3D, bản vẽ lắp ráp và giao diện mô phỏng 3D tương tác.

---

## 1. Danh Sách Các File Trong Thư Mục

| Tên File | Ngôn Ngữ / Định Dạng | Mô Tả Chức Năng |
| :--- | :--- | :--- |
| **`build_master_gun_v9_master.py`** | Python | Sinh toàn bộ hình học 3D Master của 24 chi tiết súng phun, xuất ra các định dạng chuẩn `.obj`, `.mtl`, `.3mf`, `.stl` vào thư mục `3D_Files/`. |
| **`build_interactive_master_viewer_v9.py`** | Python | Sinh giao diện 3D Viewer HTML tương tác (`Sung_Phun_Nano_3D_Viewer_Pro.html`) ở thư mục gốc với Three.js, hoạt hình thay xilanh 3 giây và bảng BOM kỹ thuật. |
| **`generate_wiring_diagram.py`** | Python | Sinh sơ đồ đấu nối dây điện công nghiệp khổ A3 Landscape (PDF / PNG) cho toàn bộ hệ thống súng phun nano. |
| **`Doi_Ten_Bodies_Trong_Part_SolidWorks.vba`** | SolidWorks VBA Macro | Macro chạy trực tiếp trong SolidWorks để tự động đổi tên toàn bộ 24 Solid Bodies trong Part sang tiếng Việt chuẩn (`01_Vo_Mat_Tren_Part1` ... `24_Nap_Day_Bang_Baseplate`). |
| **`Tao_Moi_Assembly_Tu_24_File_STL.vba`** | SolidWorks VBA Macro | Macro tự động tạo một tài liệu Assembly (`.sldasm`) mới trong SolidWorks và chèn đồng bộ 24 chi tiết `.stl` từ thư mục `3D_Files/`. |
| **`Doi_Ten_SolidWorks_1Click.vbs`** | VBScript | Script hỗ trợ đổi tên các component trực tiếp trên cụm lắp ráp SolidWorks Assembly đang mở từ Windows. |

---

## 2. Hướng Dẫn Sử Dụng Macro Trong SolidWorks

### Macro 1: Đổi tên Solid Bodies (`Doi_Ten_Bodies_Trong_Part_SolidWorks.vba`)
1. Mở file Part (`geometry_0.SLDPRT`) trong SolidWorks.
2. Trên thanh công cụ, chọn **Tools > Macro > Run...**
3. Trỏ tới file: `code_generator/Doi_Ten_Bodies_Trong_Part_SolidWorks.vba` và nhấn **Open**.
4. Toàn bộ các body `Imported1, Imported2...` sẽ được đổi tên tiếng Việt chuẩn chỉ trong 1 giây.

### Macro 2: Tạo Assembly mới từ 24 file STL (`Tao_Moi_Assembly_Tu_24_File_STL.vba`)
1. Khởi động SolidWorks.
2. Chọn **Tools > Macro > Run...**
3. Trỏ tới file: `code_generator/Tao_Moi_Assembly_Tu_24_File_STL.vba` và nhấn **Open**.
4. Cụm Assembly hoàn chỉnh sẽ được tạo và gán tọa độ chuẩn cho 24 chi tiết từ `3D_Files/`.

