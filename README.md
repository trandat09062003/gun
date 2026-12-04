# Súng Phun Sợi Nano Cao Áp Cầm Tay (Electrospinning Gun)

Dự án thiết kế và chế tạo súng phun sợi nano cầm tay sử dụng cơ cấu đẩy pít-tông bằng động cơ bước kết hợp nguồn cao áp +7kV.

## Cấu trúc thư mục

- `3D_Files/`: Các file thiết kế cơ khí (`.SLDPRT`, `.SLDASM`, `.stl`, `.3mf`) để in 3D vỏ súng, cò bóp, giá đỡ xy-lanh, con trượt và các chi tiết phụ.
- `Firmware_Arduino/`: Mã nguồn điều khiển cho Arduino Nano (`Electrospinning_Gun.ino`) và code kiểm tra mạch (`Test_Mach/Test_Mach.ino`).
- `BOM_Huong_Dan_Che_Tao.md`: Danh sách vật tư và linh kiện cần chuẩn bị.
- `So_Do_Noi_Chan_Linh_Kien.html`: Sơ đồ đấu nối chân linh kiện trực quan (mở bằng trình duyệt).
- `Huong_Dan_Chi_Tiet_Sung_Phun_Nano.txt`: Hướng dẫn lắp ráp, đấu dây và vận hành nhanh.
- `Sung_Phun_Nano_3D_Viewer_Pro.html`: Trình xem mô hình 3D lắp ráp trên trình duyệt.

## Linh kiện điện tử chính

- **Vi điều khiển:** Arduino Nano (`ATmega328P` / `ATmega328PB`)
- **Driver động cơ:** A4988 (kèm tụ lọc 100µF tại `VMOT - GND`)
- **Động cơ bước:** NEMA 17 kết hợp trục vít me T8 (bước ren 8mm)
- **Nguồn:** Adapter DC 12V, công tắc nguồn KCD1, mạch hạ áp Buck 5V (LM2596)
- **Điều khiển:** Công tắc hành trình (cò súng), nút nhấn lùi (Retract), chiết áp xoay chỉnh tốc độ
- **Cao áp:** Module cao áp đầu vào 12VDC, đầu ra +7kV (kích qua MOSFET hoặc Transistor công suất)

## Sơ đồ nối chân Arduino Nano

| Chân Arduino | Kết nối | Chức năng |
| :--- | :--- | :--- |
| `D2` | `DIR` (A4988) | Điều khiển chiều quay động cơ |
| `D3` | `STEP` (A4988) | Phát xung bước |
| `D4` | `EN` (A4988) | Bật/tắt driver |
| `D5`, `D6`, `D7` | `MS1`, `MS2`, `MS3` (A4988) | Cấu hình vi bước 1/16 |
| `D8` | Cò súng (Microswitch `C - NO`) | Bóp giữ để bơm dung dịch và bật cao áp |
| `D9` | Nút Retract | Lùi pít-tông về gốc để thay ống tiêm |
| `D11` | Chân `G` MOSFET / `B` Transistor | Kích đóng/ngắt dây âm (-) module cao áp 12V |
| `A0` | Chân giữa chiết áp | Điều chỉnh lưu lượng phun |
| `D13` | LED trạng thái | Báo hoạt động |

> **Lưu ý trên A4988:** Hàn nối tắt 2 chân `RST` và `SLP` với nhau, chỉnh biến trở `Vref` trong khoảng `0.55V - 0.70V` cho NEMA 17.

## Đấu nối module cao áp +7kV

- **Đầu vào (12VDC):** Dây đỏ (+) nối nguồn `+12V` sau công tắc KCD1; dây đen (-) đóng/ngắt qua MOSFET/Transistor điều khiển bởi `D11`.
- **Đầu ra (+7kV):** Dây trắng bọc dày nối/kẹp trực tiếp vào thân kim tiêm inox ở đầu súng; dây xanh nối ra vòng cực âm hoặc tấm thu mẫu (giữ cách ly hoàn toàn với mạch Arduino và động cơ).

## Nạp code

1. Mở `Firmware_Arduino/Electrospinning_Gun.ino` bằng Arduino IDE.
2. Không cần cài thêm thư viện ngoài.
3. Chọn board `Arduino Nano` (thử `ATmega328P (Old Bootloader)` hoặc gói `MiniCore` với chip `ATmega328PB`), chọn đúng cổng COM và nhấn **Upload**.
