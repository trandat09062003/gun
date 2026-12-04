import os
import sys
import numpy as np
import manifold3d as m3d
import trimesh
import json

print("=======================================================================")
print("  DỰNG HỆ THỐNG SÚNG PHUN NANO MASTER V9 PRO - CHUẨN DFM CÔNG NGHIỆP  ")
print("  1. CỬA SỔ VÀ NẮP MỞ NHANH PART 14 MỞ TOÀN CHIỀU DÀI (X = 128..292mm)  ")
print("  2. CƠ CẤU BẢN LỀ XOAY & KHÓA NAM CHÂM N52 CHO NẮP PART 14            ")
print("  3. GIẮC KẸP ĐỒNG CAO ÁP PART 15 TỰ ĐỘNG GÀI KIM PHUN (AUTO-DOCKING)   ")
print("  4. CON TRƯỢT PART 7 & GIÁ ĐỠ PART 8 RÃNH CHỮ U VÁT MÉP TỰ ĐỊNH TÂM    ")
print("  5. TOÀN BỘ LINH KIỆN TAY CẦM (ARDUINO, BUCK, HV, A4988) CÓ BỆ ĐỠ LIỀN")
print("=======================================================================")

output_dir = r"C:\Users\Public\Documents\Altium\08052026\Gun\3D_Files"
os.makedirs(output_dir, exist_ok=True)

def m2t(m: m3d.Manifold) -> trimesh.Trimesh:
    mesh = m.to_mesh()
    verts = mesh.vert_properties[:, :3]
    faces = mesh.tri_verts
    return trimesh.Trimesh(vertices=verts, faces=faces, process=False)

def ensure_ccw(pts):
    pts = np.array(pts)
    area = 0.5 * np.sum(pts[:, 0] * np.roll(pts[:, 1], -1) - pts[:, 1] * np.roll(pts[:, 0], -1))
    if area < 0:
        return pts[::-1].tolist()
    return pts.tolist()

def cubic_bezier(p0, p1, p2, p3, n=15):
    t = np.linspace(0, 1, n)[:, None]
    return (1-t)**3 * p0 + 3*(1-t)**2*t * p1 + 3*(1-t)*t**2 * p2 + t**3 * p3

# ==============================================================================
# 1. BỘ VỎ SÚNG CÔNG NGHIỆP DFM V9 (PART 1 & PART 2)
# ==============================================================================
def create_industrial_housing_v9():
    # Thân nòng ngoài: 305 x 58 x 44 mm
    barrel_cube = m3d.Manifold.cube([305.0, 58.0, 44.0]).translate([0.0, 0.0, -22.0])
    rail = m3d.Manifold.cylinder(305.0, 5.0, 5.0, 48).rotate([0.0, 90.0, 0.0]).translate([0.0, 55.0, 0.0])
    barrel_solid = barrel_cube + rail

    # Báng cầm công thái học bo tròn R10, nghiêng 16 độ
    pts_grip = ensure_ccw([
        [20.0, 0.0],
        [10.0, -25.0],
        [-3.0, -66.0],
        [14.0, -88.0],
        [52.0, -88.0],
        [60.0, -65.0],
        [74.0, -18.0],
        [76.0, 0.0]
    ])
    cs_grip = m3d.CrossSection([np.array(pts_grip)])
    grip_solid = cs_grip.extrude(44.0).translate([0.0, 0.0, -22.0])

    # Vòm bảo vệ cò (Trigger Guard) đúc liền công thái học siêu rộng rãi (khoảng lọt ngón tay 42mm x 42mm)
    p_out_0 = np.array([126.0, 0.0])
    p_out_1 = np.array([126.0, -28.0])
    p_out_2 = np.array([100.0, -48.0])
    p_out_3 = np.array([62.0, -44.0])
    pts_outer_curve = cubic_bezier(p_out_0, p_out_1, p_out_2, p_out_3, 25).tolist()

    pts_guard_outer = [[76.0, 0.0], [126.0, 0.0]] + pts_outer_curve[1:] + [
        [64.0, -30.0], [70.0, -18.0], [76.0, 0.0]
    ]
    cs_guard_outer = m3d.CrossSection([ensure_ccw(pts_guard_outer)])
    guard_solid = cs_guard_outer.extrude(16.0).translate([0.0, 0.0, -8.0])

    shell_solid = barrel_solid + grip_solid + guard_solid

    # Lòng rỗng thân súng (Hollow Cavity, vách dày 2.5mm)
    cavity_rear = m3d.Manifold.cube([45.5, 51.0, 39.0]).translate([2.5, 2.5, -19.5])
    cavity_motor = m3d.Manifold.cube([34.5, 46.0, 42.5]).translate([50.0, -8.0, -21.25])

    motor_bulkhead_hole = (m3d.Manifold.cylinder(8.0, 12.0, 12.0, 36).rotate([0.0, 90.0, 0.0]).translate([81.0, 14.0, 0.0]) +
                           m3d.Manifold.cylinder(8.0, 2.7, 2.7, 24).rotate([0.0, 90.0, 0.0]).translate([81.0, 14.0, -13.0]) +
                           m3d.Manifold.cylinder(8.0, 2.7, 2.7, 24).rotate([0.0, 90.0, 0.0]).translate([81.0, 14.0, 13.0]))

    cavity_front = m3d.Manifold.cube([216.0, 51.0, 39.0]).translate([86.5, 2.5, -19.5])

    pts_grip_inner = ensure_ccw([
        [22.5, -2.5],
        [12.5, -25.0],
        [-0.5, -65.0],
        [16.5, -85.5],
        [49.5, -85.5],
        [57.5, -64.0],
        [71.5, -17.5],
        [73.5, -2.5]
    ])
    cs_grip_inner = m3d.CrossSection([np.array(pts_grip_inner)])
    grip_inner = cs_grip_inner.extrude(38.0).translate([0.0, 0.0, -19.0])

    # Khoang lọt ngón tay trong vòm bảo vệ cò (cực kỳ rộng rãi, ngón tay người lớn đeo găng nhét vừa thoải mái)
    p_in_0 = np.array([118.0, 0.0])
    p_in_1 = np.array([118.0, -24.0])
    p_in_2 = np.array([96.0, -42.0])
    p_in_3 = np.array([66.5, -39.0])
    pts_inner_curve = cubic_bezier(p_in_0, p_in_1, p_in_2, p_in_3, 25).tolist()

    pts_guard_inner = [[76.0, 0.0], [118.0, 0.0]] + pts_inner_curve[1:] + [
        [65.0, -28.0], [70.5, -16.0], [76.0, 0.0]
    ]
    cs_guard_inner = m3d.CrossSection([ensure_ccw(pts_guard_inner)])
    guard_pocket = cs_guard_inner.extrude(20.0).translate([0.0, 0.0, -10.0])

    # ==========================================================================
    # CỬA SỔ THAY BƠM NANO TOÀN BỘ KHOANG TRUYỀN ĐỘNG & NÒNG SÚNG: X = 93.0 .. 292.0mm
    # Mở toàn bộ hành trình từ khớp nối mềm và vị trí lùi hết của con trượt
    # đến tận gá đầu kim (X = 292mm). Khi nắp mở, TOÀN BỘ con trượt, cần pittong
    # và xy-lanh 20ml hoàn toàn lộ thiên, KHÔNG CÒN BẤT KỲ MÁI ĐẶC NÀO CHẮN PHÍA TRÊN!
    # Người dùng nhấc thẳng đứng xy-lanh và cần pittong ra nhẹ nhàng 100%!
    # ==========================================================================
    hatch_window = m3d.Manifold.cube([199.0, 23.0, 33.0]).translate([93.0, 38.0, -16.5])

    # Khe tản nhiệt mang cá cho Driver A4988 và NEMA 17
    drv_cooling_slots = (m3d.Manifold.cube([4.0, 12.0, 24.0]).translate([15.0, 50.0, -12.0]) +
                         m3d.Manifold.cube([4.0, 12.0, 24.0]).translate([23.0, 50.0, -12.0]) +
                         m3d.Manifold.cube([4.0, 12.0, 24.0]).translate([31.0, 50.0, -12.0]))

    motor_cooling_slots = (m3d.Manifold.cube([4.0, 12.0, 24.0]).translate([60.0, 50.0, -12.0]) +
                           m3d.Manifold.cube([4.0, 12.0, 24.0]).translate([68.0, 50.0, -12.0]) +
                           m3d.Manifold.cube([4.0, 12.0, 24.0]).translate([76.0, 50.0, -12.0]))

    # Khe hở cho bánh xe chiết áp nhô 4.0mm ra ngoài cổ súng
    pot_dial_slot = m3d.Manifold.cube([20.0, 12.0, 5.0]).translate([58.0, 8.0, -2.5])

    # Cửa sổ cắm cáp nạp code USB Type-C trực tiếp từ sau gáy báng súng
    usb_port_cutout = m3d.Manifold.cube([8.0, 7.0, 11.0]).translate([4.0, -43.5, -5.5])

    shell_hollow = (shell_solid - cavity_rear - cavity_motor - cavity_front - grip_inner + motor_bulkhead_hole -
                    guard_pocket - hatch_window - drv_cooling_slots - motor_cooling_slots - pot_dial_slot - usb_port_cutout)

    box_p1 = m3d.Manifold.cube([400.0, 300.0, 50.0]).translate([-50.0, -150.0, 0.0])
    box_p2 = m3d.Manifold.cube([400.0, 300.0, 50.0]).translate([-50.0, -150.0, -50.0])

    p1 = shell_hollow ^ box_p1
    p2 = shell_hollow ^ box_p2

    # ==========================================================================
    # CÁC GIÁ ĐỠ, BỆ ĐỠ, RÃNH KẸP LIỀN THÀNH VỎ (LOẠI BỎ 100% HIỆN TƯỢNG LƠ LỬNG)
    # ==========================================================================
    # 1. BỆ ĐỠ MẠCH HẠ ÁP BUCK 5V (NÂNG LÊN CAO ĐỘ Y = -61 .. -58, NẰM NGAY DƯỚI ARDUINO)
    # Ăn liền từ thành trong vỏ (Z = +-19mm) vào đỡ mép bo mạch Buck (Z = +-7.5mm)
    buck_shelf_p1 = m3d.Manifold.cube([22.0, 3.5, 12.0]).translate([14.0, -61.5, 7.0])
    buck_shelf_p2 = m3d.Manifold.cube([22.0, 3.5, 12.0]).translate([14.0, -61.5, -19.0])
    buck_stop_p1 = m3d.Manifold.cube([3.0, 6.0, 12.0]).translate([36.0, -61.5, 7.0])
    buck_stop_p2 = m3d.Manifold.cube([3.0, 6.0, 12.0]).translate([36.0, -61.5, -19.0])
    buck_mount_p1 = buck_shelf_p1 + buck_stop_p1
    buck_mount_p2 = buck_shelf_p2 + buck_stop_p2

    # 2. RÃNH TRƯỢT KẸP ARDUINO NANO (NẰM NGANG Ở TẦNG GIỮA BÁNG SÚNG, Y = -44.5 .. -38.5)
    # Ăn liền từ thành trong vỏ (Z = +-19mm) vào kẹp 2 mép cạnh PCB Arduino Nano (Z = +-8.5mm)
    rail_solid_p1 = m3d.Manifold.cube([40.0, 6.5, 11.0]).translate([10.0, -45.0, 8.0])
    slot_p1 = m3d.Manifold.cube([42.0, 2.2, 11.5]).translate([9.0, -42.3, 8.0])
    nano_mount_p1 = rail_solid_p1 - slot_p1

    rail_solid_p2 = m3d.Manifold.cube([40.0, 6.5, 11.0]).translate([10.0, -45.0, -19.0])
    slot_p2 = m3d.Manifold.cube([42.0, 2.2, 11.5]).translate([9.0, -42.3, -19.5])
    nano_mount_p2 = rail_solid_p2 - slot_p2

    # 3. GIÁ ĐỠ ĐÁY CHO MODULE CAO ÁP 7kV TRONG KHOANG ĐUÔI TẦNG DƯỚI (Y = 1.5 .. 4.5)
    hv_bed_p1 = m3d.Manifold.cube([40.0, 3.5, 19.0]).translate([6.0, 1.0, 0.0])
    hv_bed_p2 = m3d.Manifold.cube([40.0, 3.5, 19.0]).translate([6.0, 1.0, -19.0])

    # 4. GIÁ ĐỠ STANDOFF CHO DRIVER A4988 TRONG KHOANG ĐUÔI TẦNG TRÊN (Y = 27.5 .. 30.5)
    drv_shelf_p1 = m3d.Manifold.cube([22.0, 3.5, 13.0]).translate([13.0, 27.0, 6.0])
    drv_shelf_p2 = m3d.Manifold.cube([22.0, 3.5, 13.0]).translate([13.0, 27.0, -19.0])

    # 5. BỆ ĐỠ VÀ CHỐT ĐỊNH VỊ CHO VI CÔNG TẮC OMRON SS-5GL TRONG PART 2
    sw_pedestal = m3d.Manifold.cube([22.0, 12.0, 10.5]).translate([41.0, -18.0, -19.0])
    sw_pin1 = m3d.Manifold.cylinder(3.5, 1.1, 1.1, 24).translate([45.5, -11.0, -9.0])
    sw_pin2 = m3d.Manifold.cylinder(3.5, 1.1, 1.1, 24).translate([55.0, -11.0, -9.0])
    sw_bracket = sw_pedestal + sw_pin1 + sw_pin2

    # 6. TRỤ XOAY CÒ BÓP PHI 3.0mm ĐÚC LIỀN CHIA ĐÔI CHO PART 1 VÀ PART 2
    trig_pin_p1 = m3d.Manifold.cylinder(8.0, 1.45, 1.45, 24).translate([65.0, -7.0, 0.0])
    trig_pin_p2 = m3d.Manifold.cylinder(8.0, 1.45, 1.45, 24).translate([65.0, -7.0, -8.0])

    # 7. Ổ TRỤC VÀ HỘP GIỮ NÚM XOAY CHIẾT ÁP TẠI CỔ SÚNG
    pot_cradle_p1 = (m3d.Manifold.cube([14.0, 12.0, 4.0]).translate([61.0, 2.0, 0.0]) -
                     m3d.Manifold.cylinder(4.5, 5.2, 5.2, 36).rotate([0.0, 90.0, 0.0]).translate([60.5, 8.0, 0.0]))
    pot_cradle_p2 = (m3d.Manifold.cube([14.0, 12.0, 4.0]).translate([61.0, 2.0, -4.0]) -
                     m3d.Manifold.cylinder(4.5, 5.2, 5.2, 36).rotate([0.0, 90.0, 0.0]).translate([60.5, 8.0, -4.5]))

    # 8. GỜ KHÓA ĐỊNH VỊ CHO PART 8 (GIÁ ĐỠ XY-LANH) & PART 10 (GÁ ĐẦU KIM)
    p8_lock_p1 = m3d.Manifold.cube([3.0, 12.0, 19.0]).translate([191.0, 23.0, 0.0]) + m3d.Manifold.cube([3.0, 12.0, 19.0]).translate([216.0, 23.0, 0.0])
    p8_lock_p2 = m3d.Manifold.cube([3.0, 12.0, 19.0]).translate([191.0, 23.0, -19.0]) + m3d.Manifold.cube([3.0, 12.0, 19.0]).translate([216.0, 23.0, -19.0])
    p10_lock_p1 = m3d.Manifold.cube([3.0, 12.0, 19.0]).translate([273.0, 26.0, 0.0]) + m3d.Manifold.cube([3.0, 12.0, 19.0]).translate([292.0, 26.0, 0.0])
    p10_lock_p2 = m3d.Manifold.cube([3.0, 12.0, 19.0]).translate([273.0, 26.0, -19.0]) + m3d.Manifold.cube([3.0, 12.0, 19.0]).translate([292.0, 26.0, -19.0])

    # 9. LỖ CỐI BẢN LỀ XOAY CHO NẮP PART 14 (TẠI X = 104.0mm, Y = 50.0mm)
    hinge_boss_p1 = m3d.Manifold.cube([7.0, 7.0, 3.5]).translate([101.5, 47.0, 15.5])
    hinge_hole_p1 = m3d.Manifold.cylinder(5.0, 1.6, 1.6, 24).translate([104.0, 50.0, 14.5])
    hinge_p1 = hinge_boss_p1 - hinge_hole_p1

    hinge_boss_p2 = m3d.Manifold.cube([7.0, 7.0, 3.5]).translate([101.5, 47.0, -19.0])
    hinge_hole_p2 = m3d.Manifold.cylinder(5.0, 1.6, 1.6, 24).translate([104.0, 50.0, -19.5])
    hinge_p2 = hinge_boss_p2 - hinge_hole_p2

    # 10. HỐC NAM CHÂM N52 HÍT GIỮ NẮP PART 14 TRÊN THÀNH VỎ (4 HỐC PHI 5.2 x 2.2mm)
    mag_recesses_p1 = (m3d.Manifold.cylinder(2.5, 2.6, 2.6, 24).translate([180.0, 38.0, 13.5]) +
                       m3d.Manifold.cylinder(2.5, 2.6, 2.6, 24).translate([280.0, 38.0, 13.5]))
    mag_recesses_p2 = (m3d.Manifold.cylinder(2.5, 2.6, 2.6, 24).translate([180.0, 38.0, -13.5]) +
                       m3d.Manifold.cylinder(2.5, 2.6, 2.6, 24).translate([280.0, 38.0, -13.5]))

    p1 = (p1 + buck_mount_p1 + nano_mount_p1 + drv_shelf_p1 + 
          hv_bed_p1 + trig_pin_p1 + pot_cradle_p1 + p8_lock_p1 + p10_lock_p1 + hinge_p1) - mag_recesses_p1

    p2 = (p2 + buck_mount_p2 + nano_mount_p2 + drv_shelf_p2 + 
          hv_bed_p2 + sw_bracket + trig_pin_p2 + pot_cradle_p2 + p8_lock_p2 + p10_lock_p2 + hinge_p2) - mag_recesses_p2

    # 4 Lỗ bắt vít nắp đáy Baseplate M2.5
    for bx, bz in [(14.0, 13.0), (38.0, 13.0)]:
        boss = m3d.Manifold.cylinder(7.0, 3.2, 3.2, 24).rotate([90.0, 0.0, 0.0]).translate([bx, -88.0, bz])
        hole = m3d.Manifold.cylinder(9.0, 1.15, 1.15, 24).rotate([90.0, 0.0, 0.0]).translate([bx, -87.0, bz])
        p1 = (p1 + boss) - hole
    for bx, bz in [(14.0, -13.0), (38.0, -13.0)]:
        boss = m3d.Manifold.cylinder(7.0, 3.2, 3.2, 24).rotate([90.0, 0.0, 0.0]).translate([bx, -88.0, bz])
        hole = m3d.Manifold.cylinder(9.0, 1.15, 1.15, 24).rotate([90.0, 0.0, 0.0]).translate([bx, -87.0, bz])
        p2 = (p2 + boss) - hole

    # 12 Lỗ bắt vít liên kết 2 nửa vỏ M3 đặt ngoài khu vực nắp mở nhanh
    screw_coords = [
        [15.0, 38.0], [45.0, 38.0], [70.0, 38.0], [95.0, 46.0],
        [110.0, 8.0], [170.0, 8.0], [230.0, 8.0], [285.0, 8.0],
        [18.0, -40.0], [14.0, -75.0], [45.0, -75.0], [60.0, -15.0]
    ]
    for sx, sy in screw_coords:
        boss_p1 = m3d.Manifold.cylinder(12.0, 3.5, 3.5, 24).translate([sx, sy, 7.0])
        hole_p1 = m3d.Manifold.cylinder(15.0, 1.45, 1.45, 24).translate([sx, sy, 6.0])
        p1 = (p1 + boss_p1) - hole_p1

        boss_p2 = m3d.Manifold.cylinder(12.0, 3.5, 3.5, 24).translate([sx, sy, -19.0])
        hole_p2 = m3d.Manifold.cylinder(15.0, 1.45, 1.45, 24).translate([sx, sy, -20.0])
        p2 = (p2 + boss_p2) - hole_p2

    return p1, p2

# ==============================================================================
# 2. BỘ ĐIỆN TỬ VÀ ĐIỀU KHIỂN CHUẨN CƠ ĐIỆN TỬ V9 PRO
# ==============================================================================
def create_electronics_v9():
    # 1. MẠCH HẠ ÁP BUCK DC-DC 5V-3A: NÂNG LÊN CAO ĐỘ Y = -58.0 .. -50.9mm
    # NẰM GẦN ARDUINO NANO (Y = -48.0mm), CÁCH CÁC CHÂN CÔNG TẮC ĐÁY 14mm!
    # Không còn nằm sát đáy, đấu nối dây 12V và 5V cực kỳ gọn gàng!
    buck_pcb = m3d.Manifold.cube([22.0, 1.6, 16.0]).translate([14.0, -58.0, -8.0])
    buck_ind = m3d.Manifold.cube([6.8, 4.0, 6.8]).translate([23.0, -56.4, -3.4])
    buck_pot = m3d.Manifold.cube([4.2, 4.0, 4.2]).translate([15.5, -56.4, -2.1])
    buck_caps = (m3d.Manifold.cylinder(5.5, 2.5, 2.5, 24).rotate([-90.0, 0.0, 0.0]).translate([18.0, -56.4, -5.0]) +
                 m3d.Manifold.cylinder(5.5, 2.5, 2.5, 24).rotate([-90.0, 0.0, 0.0]).translate([31.0, -56.4, -5.0]))
    buck_module = buck_pcb + buck_ind + buck_pot + buck_caps

    # 2. VI ĐIỀU KHIỂN ARDUINO NANO (NẰM NGANG Ở TẦNG GIỮA BÁNG SÚNG, Y = -48 .. -37)
    # Cổng Type-C quay thẳng ra gáy báng súng cắm nạp code trực tiếp từ ngoài!
    nano_pcb = m3d.Manifold.cube([44.0, 1.6, 18.0]).translate([7.0, -42.0, -9.0])
    nano_usb = (m3d.Manifold.cube([7.5, 3.2, 9.0]).translate([6.5, -40.4, -4.5]) -
                m3d.Manifold.cube([7.0, 2.0, 7.0]).translate([6.0, -39.8, -3.5]))
    nano_mcu = m3d.Manifold.cube([7.0, 1.2, 7.0]).translate([30.0, -40.4, -3.5])
    nano_crystal = m3d.Manifold.cube([11.0, 3.0, 4.5]).translate([17.0, -40.4, -7.5])
    nano_rst = m3d.Manifold.cube([4.0, 2.0, 3.0]).translate([42.0, -40.4, -1.5])
    pins_l = m3d.Manifold.cube([38.1, 6.0, 1.5]).translate([10.0, -48.0, -8.5])
    pins_r = m3d.Manifold.cube([38.1, 6.0, 1.5]).translate([10.0, -48.0, 7.0])
    arduino_nano = nano_pcb + nano_usb + nano_mcu + nano_crystal + nano_rst + pins_l + pins_r

    # 3. DRIVER A4988 KÈM HEATSINK (KHOANG ĐUÔI TẦNG TRÊN: X = 14 .. 34, Y = 30 .. 38)
    drv_pcb = m3d.Manifold.cube([20.4, 1.6, 15.3]).translate([14.0, 30.0, -7.65])
    drv_chip = m3d.Manifold.cube([5.0, 1.0, 5.0]).translate([21.7, 31.6, -2.5])
    drv_hs_base = m3d.Manifold.cube([9.0, 1.5, 9.0]).translate([19.7, 32.6, -4.5])
    drv_hs_fins = (m3d.Manifold.cube([9.0, 4.0, 1.0]).translate([19.7, 34.1, -4.0]) +
                   m3d.Manifold.cube([9.0, 4.0, 1.0]).translate([19.7, 34.1, -1.5]) +
                   m3d.Manifold.cube([9.0, 4.0, 1.0]).translate([19.7, 34.1, 1.0]) +
                   m3d.Manifold.cube([9.0, 4.0, 1.0]).translate([19.7, 34.1, 3.5]))
    driver_a4988 = drv_pcb + drv_chip + drv_hs_base + drv_hs_fins

    # 4. MODULE CAO ÁP 7kV (KHOANG ĐUÔI TẦNG DƯỚI: X = 6 .. 48, Y = 4 .. 24)
    hv_block = m3d.Manifold.cube([38.0, 20.0, 20.0]).translate([6.0, 4.0, -10.0])
    hv_potting = m3d.Manifold.cylinder(6.0, 4.0, 4.0, 24).rotate([0.0, 90.0, 0.0]).translate([44.0, 14.0, 0.0])
    hv_module = hv_block + hv_potting

    # 5. VI CÔNG TẮC HÀNH TRÌNH OMRON SS-5GL KÈM CẦN GẠT INOX
    sw_body = (m3d.Manifold.cube([19.5, 10.0, 6.4]).translate([41.5, -18.0, -8.5]) -
               m3d.Manifold.cylinder(8.0, 1.2, 1.2, 24).translate([45.5, -13.0, -9.0]) -
               m3d.Manifold.cylinder(8.0, 1.2, 1.2, 24).translate([55.0, -13.0, -9.0]))
    sw_btn = m3d.Manifold.cube([2.5, 2.0, 2.5]).translate([56.5, -8.0, -6.5])
    sw_lever = m3d.Manifold.cube([18.0, 0.8, 3.0]).translate([42.5, -7.2, -6.0])
    sw_lugs = (m3d.Manifold.cube([4.0, 0.6, 2.0]).translate([43.5, -20.5, -6.5]) +
               m3d.Manifold.cube([4.0, 0.6, 2.0]).translate([50.5, -20.5, -6.5]) +
               m3d.Manifold.cube([4.0, 0.6, 2.0]).translate([57.5, -20.5, -6.5]))
    microswitch = sw_body + sw_btn + sw_lever + sw_lugs

    # 6. CÒ BÓP PHUN NANO CÔNG THÁI HỌC CỰC KỲ MƯỢT MÀ, TO BẢN & LỒI RA (PART 20: DÀY 12mm)
    # Mặt tì ngón tay công thái học lõm nhẹ R42mm, móc ngón dưới chống trượt
    p0 = np.array([68.0, -8.0])
    p1 = np.array([76.0, -14.0])
    p2 = np.array([77.0, -25.0])
    p3 = np.array([81.0, -34.0])
    pts_front = cubic_bezier(p0, p1, p2, p3, 20).tolist()

    p_tip0 = np.array([81.0, -34.0])
    p_tip1 = np.array([81.5, -36.0])
    p_tip2 = np.array([77.5, -36.5])
    p_tip3 = np.array([75.0, -34.5])
    pts_tip = cubic_bezier(p_tip0, p_tip1, p_tip2, p_tip3, 10).tolist()

    p_back0 = np.array([75.0, -34.5])
    p_back1 = np.array([73.0, -26.0])
    p_back2 = np.array([70.0, -16.0])
    p_back3 = np.array([66.0, -10.0])
    pts_back = cubic_bezier(p_back0, p_back1, p_back2, p_back3, 15).tolist()

    pts_cam = [
        [62.0, -11.0],
        [55.0, -12.5],
        [52.0, -10.5],
        [52.0, -8.0],
        [56.0, -7.0],
        [62.0, -6.0],
        [65.0, -5.0]
    ]

    pts_trig_all = ensure_ccw(pts_front + pts_tip[1:] + pts_back[1:] + pts_cam)
    cs_trig = m3d.CrossSection([pts_trig_all])
    trig_blade = cs_trig.extrude(12.0).translate([0.0, 0.0, -6.0])

    pivot_boss = m3d.Manifold.cylinder(12.0, 4.2, 4.2, 36).translate([65.0, -7.0, -6.0])
    pivot_hole = m3d.Manifold.cylinder(14.0, 1.6, 1.6, 36).translate([65.0, -7.0, -7.0])

    # 3 rãnh ma sát ngang chống trơn trượt cắt theo trục Z (hoàn toàn không có dị vật thừa)
    grooves = m3d.Manifold()
    for gx, gy in [(77.0, -18.0), (77.5, -23.0), (78.5, -28.0)]:
        g = m3d.Manifold.cylinder(14.0, 0.8, 0.8, 24).translate([gx, gy, -7.0])
        grooves = grooves + g

    trigger = (trig_blade + pivot_boss) - pivot_hole - grooves

    # 7. CHIẾT ÁP BÁNH XE B10K NÚM XOAY VI CHỈNH TỐC ĐỘ (PART 21)
    pot_wheel = m3d.Manifold.cylinder(3.6, 9.0, 9.0, 48).translate([68.0, 8.0, -1.8])
    pot_body = m3d.Manifold.cube([10.0, 9.0, 3.6]).translate([63.0, -1.0, -1.8])
    pot_lug1 = m3d.Manifold.cube([0.8, 3.0, 0.6]).translate([64.5, -4.0, -0.3])
    pot_lug2 = m3d.Manifold.cube([0.8, 3.0, 0.6]).translate([67.5, -4.0, -0.3])
    pot_lug3 = m3d.Manifold.cube([0.8, 3.0, 0.6]).translate([70.5, -4.0, -0.3])
    tw_knurl = pot_wheel + pot_body + pot_lug1 + pot_lug2 + pot_lug3

    # 8. CÔNG TẮC BẬP BÊNH KCD1 ĐỎ SIÊU CHÂN THẬT (PART 22 - MẶT ĐÁY BASEPLATE)
    sw_frame = m3d.Manifold.cube([15.0, 2.0, 10.5]).translate([17.0 - 7.5, -88.0, -5.25])
    barb1 = m3d.Manifold.cube([1.2, 10.0, 8.5]).translate([17.0 - 6.5, -86.0, -4.25])
    barb2 = m3d.Manifold.cube([1.2, 10.0, 8.5]).translate([17.0 + 5.3, -86.0, -4.25])
    rocker = m3d.Manifold.cube([11.0, 3.5, 7.5]).rotate([0.0, 0.0, 12.0]).translate([17.0 - 5.5, -89.5, -3.75])
    lug1 = m3d.Manifold.cube([0.8, 6.5, 3.0]).translate([17.0 - 3.5, -76.0, -1.5])
    lug2 = m3d.Manifold.cube([0.8, 6.5, 3.0]).translate([17.0 + 2.7, -76.0, -1.5])
    kcd1_switch = sw_frame + barb1 + barb2 + rocker + lug1 + lug2

    # 9. JACK NGUỒN DC 12V KIM LOẠI REN M8 SIÊU CHÂN THẬT (PART 23 - MẶT ĐÁY BASEPLATE)
    dc_flange = m3d.Manifold.cylinder(1.5, 5.0, 5.0, 36).rotate([90.0, 0.0, 0.0]).translate([35.0, -88.0, 0.0])
    dc_barrel = m3d.Manifold.cylinder(11.0, 3.9, 3.9, 36).rotate([-90.0, 0.0, 0.0]).translate([35.0, -88.0, 0.0])
    dc_nut = m3d.Manifold.cylinder(2.5, 5.8, 5.8, 6).rotate([90.0, 0.0, 0.0]).translate([35.0, -85.0, 0.0])
    dc_bore = m3d.Manifold.cylinder(10.0, 2.75, 2.75, 36).rotate([-90.0, 0.0, 0.0]).translate([35.0, -89.6, 0.0])
    dc_pin = m3d.Manifold.cylinder(8.0, 1.05, 1.05, 24).rotate([-90.0, 0.0, 0.0]).translate([35.0, -87.5, 0.0])
    dc_lug1 = m3d.Manifold.cube([0.8, 5.0, 2.5]).translate([35.0 - 1.5, -77.0, -1.25])
    dc_lug2 = m3d.Manifold.cube([0.8, 5.0, 2.5]).translate([35.0 + 1.0, -77.0, -1.25])
    dc_jack = (dc_flange + dc_barrel + dc_nut) - dc_bore + dc_pin + dc_lug1 + dc_lug2

    # 10. NẮP ĐẾ ĐÁY PHẲNG (BASEPLATE ĐỨNG THẲNG 90 ĐỘ VỮNG CHÃI TRÊN BÀN - PART 24)
    base_plate = m3d.Manifold.cube([40.0, 2.5, 36.0]).translate([10.0, -88.0, -18.0])
    hole_sw = m3d.Manifold.cube([15.2, 4.0, 10.6]).translate([17.0 - 7.6, -89.0, -5.3])
    hole_dc = m3d.Manifold.cylinder(5.0, 4.25, 4.25, 36).rotate([90.0, 0.0, 0.0]).translate([35.0, -87.0, 0.0])
    dc_nut_pocket = m3d.Manifold.cylinder(2.0, 6.2, 6.2, 24).rotate([90.0, 0.0, 0.0]).translate([35.0, -85.5, 0.0])
    baseplate = base_plate - hole_sw - hole_dc - dc_nut_pocket

    for sx, sz in [(14.0, -13.0), (14.0, 13.0), (38.0, -13.0), (38.0, 13.0)]:
        th = m3d.Manifold.cylinder(5.0, 1.4, 1.4, 24).rotate([90.0, 0.0, 0.0]).translate([sx, -87.0, sz])
        cs = m3d.Manifold.cylinder(1.5, 2.7, 1.4, 24).rotate([90.0, 0.0, 0.0]).translate([sx, -88.5, sz])
        baseplate = baseplate - th - cs

    return (hv_module, driver_a4988, arduino_nano, buck_module, microswitch, 
            trigger, tw_knurl, kcd1_switch, dc_jack, baseplate)

# ==============================================================================
# 3. HỆ CƠ KHÍ TRUYỀN ĐỘNG & THAY BƠM NANO DROP-IN V9 CHUẨN CÔNG NGHIỆP
# ==============================================================================
def create_kinematic_actuator_v9():
    # ==========================================================================
    # 1. CON TRƯỢT PITTONG (PART 7): MÁNG NGÀM ĐĨA ĐUÔI CHỮ T VÁT MÉP TỰ ĐỊNH TÂM
    # Lỗ đĩa đuôi cần pittong rộng 24mm, xẻ rãnh chữ U hở mặt trên, vát phễu 45 độ
    # Cán pittong và đĩa đuôi thả thẳng từ trên xuống tự trượt vào ổ kẹp!
    # ==========================================================================
    p7_slider = (m3d.Manifold.cube([22.0, 36.0, 32.0]).translate([130.0, 14.0, -16.0]) - 
                 m3d.Manifold.cylinder(24.0, 5.2, 5.2, 36).rotate([0.0, 90.0, 0.0]).translate([129.0, 14.0, 0.0]) -
                 m3d.Manifold.cylinder(24.0, 2.7, 2.7, 24).rotate([0.0, 90.0, 0.0]).translate([129.0, 14.0, -13.0]) -
                 m3d.Manifold.cylinder(24.0, 2.7, 2.7, 24).rotate([0.0, 90.0, 0.0]).translate([129.0, 14.0, 13.0]))
    
    pusher_base = m3d.Manifold.cube([18.0, 26.0, 26.0]).translate([138.0, 24.0, -13.0])
    
    # Rãnh đón thân cần pittong (phi 10mm, vát miệng phễu)
    rod_cyl = m3d.Manifold.cylinder(20.0, 5.2, 5.2, 24).rotate([0.0, 90.0, 0.0]).translate([137.0, 38.0, 0.0])
    rod_box = m3d.Manifold.cube([20.0, 20.0, 10.4]).translate([137.0, 38.0, -5.2])
    rod_funnel = m3d.Manifold.cube([20.0, 8.0, 18.0]).translate([137.0, 42.0, -9.0])
    rod_u = rod_cyl + rod_box + rod_funnel

    # Rãnh khóa đĩa đuôi pittong (phi 24mm, dày 3.8mm, vát miệng phễu)
    disc_cyl = m3d.Manifold.cylinder(3.8, 12.2, 12.2, 36).rotate([0.0, 90.0, 0.0]).translate([145.5, 38.0, 0.0])
    disc_box = m3d.Manifold.cube([3.8, 20.0, 24.4]).translate([145.5, 38.0, -12.2])
    disc_funnel = m3d.Manifold.cube([3.8, 8.0, 30.0]).translate([145.5, 42.0, -15.0])
    disc_u = disc_cyl + disc_box + disc_funnel

    p7 = p7_slider + (pusher_base - rod_u - disc_u)

    rail1 = m3d.Manifold.cylinder(185.0, 2.5, 2.5, 24).rotate([0.0, 90.0, 0.0]).translate([105.0, 14.0, -13.0])
    rail2 = m3d.Manifold.cylinder(185.0, 2.5, 2.5, 24).rotate([0.0, 90.0, 0.0]).translate([105.0, 14.0, 13.0])

    # ==========================================================================
    # 2. GIÁ ĐỠ XY-LANH (PART 8 / PART 9 SÁNG CHẾ): MÁNG CHỮ U + KHÓA TAI BÍCH
    # Máng đỡ thân xy-lanh R=8.8mm, rãnh khóa tai bích dày 3.6mm, R=15.5mm.
    # Toàn bộ miệng máng được vát phễu 45 độ đón tai bích tự lọt vào rãnh,
    # khóa chặt 100% không thể trôi dọc trục X khi pittong đẩy hoặc kéo.
    # ==========================================================================
    p8_base = m3d.Manifold.cube([22.0, 42.0, 36.0]).translate([193.0, 2.0, -18.0])
    
    # Máng chữ U đón thân xy-lanh phi 17mm
    cut_cyl = m3d.Manifold.cylinder(24.0, 8.8, 8.8, 36).rotate([0.0, 90.0, 0.0]).translate([192.0, 38.0, 0.0])
    cut_box = m3d.Manifold.cube([24.0, 20.0, 17.6]).translate([192.0, 38.0, -8.8])
    cut_funnel = m3d.Manifold.cube([24.0, 8.0, 26.0]).translate([192.0, 42.0, -13.0])
    p8_u_cut = cut_cyl + cut_box + cut_funnel

    # Rãnh đón tai bích ngang (Flange Slot)
    slot_cyl = m3d.Manifold.cylinder(3.6, 15.5, 15.5, 36).rotate([0.0, 90.0, 0.0]).translate([193.8, 38.0, 0.0])
    slot_box = m3d.Manifold.cube([3.6, 20.0, 31.0]).translate([193.8, 38.0, -15.5])
    slot_funnel = m3d.Manifold.cube([3.6, 8.0, 38.0]).translate([193.8, 43.0, -19.0])
    p8_slot_cut = slot_cyl + slot_box + slot_funnel

    screw_pass = m3d.Manifold.cylinder(24.0, 5.5, 5.5, 24).rotate([0.0, 90.0, 0.0]).translate([192.0, 14.0, 0.0])
    p8 = p8_base - p8_u_cut - p8_slot_cut - screw_pass

    # ==========================================================================
    # 3. GÁ ĐẦU KIM (PART 9 / PART 10 SÁNG CHẾ): MÁNG ĐỠ CÔN LUER + HỐC GIẮC CAO ÁP
    # Miệng chữ U đón đầu côn Luer phi 7mm vát miệng phễu.
    # Tích hợp khoang lắp giắc kẹp lá đồng tiếp xúc cao áp đàn hồi tự gài Part 15.
    # ==========================================================================
    p10_base = m3d.Manifold.cube([16.0, 42.0, 36.0]).translate([275.0, 2.0, -18.0])
    luer_cyl = m3d.Manifold.cylinder(18.0, 3.6, 3.6, 36).rotate([0.0, 90.0, 0.0]).translate([274.0, 38.0, 0.0])
    luer_box = m3d.Manifold.cube([18.0, 20.0, 7.2]).translate([274.0, 38.0, -3.6])
    luer_funnel = m3d.Manifold.cube([18.0, 8.0, 14.0]).translate([274.0, 41.0, -7.0])
    luer_u = luer_cyl + luer_box + luer_funnel

    clip_pocket = m3d.Manifold.cube([14.0, 8.0, 8.0]).translate([276.0, 30.0, -4.0])
    hv_wire_tunnel = m3d.Manifold.cylinder(30.0, 2.0, 2.0, 24).rotate([0.0, 90.0, 0.0]).translate([265.0, 20.0, 0.0])
    p10 = p10_base - luer_u - clip_pocket - hv_wire_tunnel - screw_pass.translate([82.0, 0.0, 0.0])

    # ==========================================================================
    # 4. GIẮC KẸP LÁ ĐỒNG TIẾP XÚC CAO ÁP TỰ ĐỘNG (PART 15): DẠNG NGÀM V ĐÀN HỒI
    # Bằng đồng phốt pho đàn hồi mạ vàng/thiếc. Gồm chân hàn dây cao áp 10kV ở đáy
    # và 2 lá kẹp chữ V vuốt cong lên trên. Khi thả kim tiêm (phi 0.8mm) từ trên xuống,
    # thân kim trượt vào rãnh chữ V, ép 2 lá kẹp mở nhẹ và ôm chặt lấy thân kim,
    # truyền điện áp +7kV ổn định, KHÔNG tóe lửa, KHÔNG cần siết ốc, nhấc ra dễ dàng!
    # ==========================================================================
    clip_base = m3d.Manifold.cube([10.0, 2.0, 6.0]).translate([277.0, 33.0, -3.0])
    eyelet = (m3d.Manifold.cube([4.0, 3.0, 1.2]).translate([275.0, 30.5, -0.6]) - 
              m3d.Manifold.cylinder(2.0, 0.8, 0.8, 24).translate([277.0, 32.0, -1.0]))
    prong_l = m3d.Manifold.cube([8.0, 6.0, 0.8]).translate([278.0, 35.0, -1.2])
    prong_r = m3d.Manifold.cube([8.0, 6.0, 0.8]).translate([278.0, 35.0, 0.4])
    flare_l = m3d.Manifold.cube([8.0, 2.0, 1.2]).rotate([25.0, 0.0, 0.0]).translate([278.0, 40.0, -1.5])
    flare_r = m3d.Manifold.cube([8.0, 2.0, 1.2]).rotate([-25.0, 0.0, 0.0]).translate([278.0, 40.0, 1.5])
    p15_copper = clip_base + eyelet + prong_l + prong_r + flare_l + flare_r

    # ==========================================================================
    # 5. NẮP MỞ NHANH TOÀN CHIỀU DÀI NÒNG SÚNG (PART 14): CÁNH MỞ CÔNG THÁI HỌC 2 BÊN & MỎ BẬT
    # Chiều dài 188.5mm (phủ trọn từ X = 103.0 đến X = 291.5mm).
    # Đuôi nắp có 2 chốt xoay bản lề phi 3.0mm tại X = 104.0, Y = 50.0mm.
    # TÍCH HỢP 2 CÁNH TAI MỞ NHÔ RA HAI BÊN (Z = +-23.5mm, nhô ra 7.5mm mỗi bên) VÀ MỎ BẬT TRƯỚC:
    # Người dùng dùng ngón cái và ngón trỏ móc vào 2 cánh hai bên hoặc đẩy mỏ trước để mở cực kỳ nhẹ nhàng!
    # ==========================================================================
    lid_body = m3d.Manifold.cube([188.5, 17.0, 32.0]).translate([103.0, 41.0, -16.0])
    lid_top_curve = m3d.Manifold.cylinder(188.5, 5.0, 5.0, 36).rotate([0.0, 90.0, 0.0]).translate([103.0, 55.0, 0.0])

    # Cánh mở tiện dụng 2 bên vát cong khí động học (Z = +-22.5mm, nhô ra 6.5mm mỗi bên)
    pts_wing_l = [
        [252.0, 16.0],
        [268.0, 22.5],
        [288.0, 22.5],
        [290.0, 16.0]
    ]
    cs_wl = m3d.CrossSection([ensure_ccw(pts_wing_l)])
    wing_l = cs_wl.extrude(4.0).rotate([90.0, 0.0, 0.0]).translate([0.0, 51.0, 0.0])

    pts_wing_r = [
        [252.0, -16.0],
        [268.0, -22.5],
        [288.0, -22.5],
        [290.0, -16.0]
    ]
    cs_wr = m3d.CrossSection([ensure_ccw(pts_wing_r)])
    wing_r = cs_wr.extrude(4.0).rotate([90.0, 0.0, 0.0]).translate([0.0, 51.0, 0.0])

    # Rãnh vát lõm dưới cánh để móc ngón tay lật nắp cực bám
    scoop_l = m3d.Manifold.cylinder(42.0, 2.5, 2.5, 36).rotate([0.0, 90.0, 0.0]).translate([250.0, 46.5, 20.0])
    scoop_r = m3d.Manifold.cylinder(42.0, 2.5, 2.5, 36).rotate([0.0, 90.0, 0.0]).translate([250.0, 46.5, -20.0])
    wings = (wing_l - scoop_l) + (wing_r - scoop_r)

    # Mỏ bật nắp phía trước cho ngón cái (Front Thumb Beak)
    front_beak = (m3d.Manifold.cube([6.0, 5.0, 16.0]).translate([288.0, 51.0, -8.0]) -
                  m3d.Manifold.cube([5.0, 8.0, 18.0]).rotate([0.0, 0.0, 30.0]).translate([292.0, 49.0, -9.0]))

    # Chốt trục bản lề xoay ở đuôi nắp (phi 3.0mm, dài 4mm mỗi bên) tại X = 104.0, Y = 50.0
    hinge_pin_p1 = m3d.Manifold.cylinder(4.0, 1.45, 1.45, 24).translate([104.0, 50.0, 14.5])
    hinge_pin_p2 = m3d.Manifold.cylinder(4.0, 1.45, 1.45, 24).translate([104.0, 50.0, -18.5])

    p14_lid = lid_body + lid_top_curve + wings + front_beak + hinge_pin_p1 + hinge_pin_p2

    # Vòm bán nguyệt tì giữ thân xy-lanh bên trong nắp (chống nảy, ép chặt xy-lanh xuống Part 8)
    inner_hollow = m3d.Manifold.cylinder(186.0, 9.5, 9.5, 48).rotate([0.0, 90.0, 0.0]).translate([104.5, 38.0, 0.0])
    p14_lid = p14_lid - inner_hollow

    # 4 Hốc nam châm Neodymium N52 (phi 5.2 x 2.2mm)
    for mx, mz in [(180.0, -13.5), (180.0, 13.5), (280.0, -13.5), (280.0, 13.5)]:
        mag = m3d.Manifold.cylinder(2.5, 2.6, 2.6, 24).translate([mx, 41.5, mz])
        p14_lid = p14_lid - mag

    # ==========================================================================
    # 6. ĐẦU SÚNG CÁCH ĐIỆN VÀ VÒNG BẢN CỰC ÂM
    # ==========================================================================
    p11 = m3d.Manifold.cylinder(5.0, 21.0, 19.5, 48).rotate([0.0, 90.0, 0.0]).translate([295.0, 38.0, 0.0])
    for i, r_out in enumerate([19.5, 17.5, 15.5, 13.5, 11.5]):
        stage = m3d.Manifold.cylinder(6.0, r_out, r_out - 1.5, 48).rotate([0.0, 90.0, 0.0]).translate([300.0 + i * 6.0, 38.0, 0.0])
        p11 = p11 + stage
    bore = m3d.Manifold.cylinder(38.0, 5.0, 9.0, 48).rotate([0.0, 90.0, 0.0]).translate([294.0, 38.0, 0.0])
    p11 = p11 - bore

    ring_outer = m3d.Manifold.cylinder(4.0, 11.0, 11.0, 48).rotate([0.0, 90.0, 0.0]).translate([326.0, 38.0, 0.0])
    ring_inner = m3d.Manifold.cylinder(6.0, 8.8, 8.8, 48).rotate([0.0, 90.0, 0.0]).translate([325.0, 38.0, 0.0])
    p11b = ring_outer - ring_inner

    # ==========================================================================
    # 7. XY-LANH VÀ CẦN PITTONG CHUẨN Y TẾ 20ML
    # ==========================================================================
    barrel = m3d.Manifold.cylinder(85.0, 8.0, 8.0, 64).rotate([0.0, 90.0, 0.0]).translate([195.0, 38.0, 0.0]) - m3d.Manifold.cylinder(84.0, 7.25, 7.25, 48).rotate([0.0, 90.0, 0.0]).translate([196.0, 38.0, 0.0])
    flange = m3d.Manifold.cylinder(2.2, 14.0, 14.0, 48).rotate([0.0, 90.0, 0.0]).translate([194.5, 38.0, 0.0])
    luer = m3d.Manifold.cylinder(9.0, 2.25, 2.25, 36).rotate([0.0, 90.0, 0.0]).translate([280.0, 38.0, 0.0])
    needle = m3d.Manifold.cylinder(38.0, 0.4, 0.4, 24).rotate([0.0, 90.0, 0.0]).translate([289.0, 38.0, 0.0])
    p12_syringe = barrel + flange + luer + needle

    plunger_rod = m3d.Manifold.cylinder(55.0, 4.0, 4.0, 36).rotate([0.0, 90.0, 0.0]).translate([148.0, 38.0, 0.0])
    thumb_disc = m3d.Manifold.cylinder(2.5, 11.0, 11.0, 48).rotate([0.0, 90.0, 0.0]).translate([146.5, 38.0, 0.0])
    rubber_seal = m3d.Manifold.cylinder(8.0, 7.25, 7.25, 48).rotate([0.0, 90.0, 0.0]).translate([198.0, 38.0, 0.0])
    p13_plunger = plunger_rod + thumb_disc + rubber_seal

    # ==========================================================================
    # 8. ĐỘNG CƠ BƯỚC NEMA 17, KHỚP NỐI VÀ TRỤC VÍT ME T8 (ĐỒNG TÂM Y = 14.0mm)
    # ==========================================================================
    nema_body = m3d.Manifold.cube([34.0, 42.0, 42.0]).translate([50.5, -7.0, -21.0])
    nema_pilot = m3d.Manifold.cylinder(2.0, 11.0, 11.0, 36).rotate([0.0, 90.0, 0.0]).translate([84.5, 14.0, 0.0])
    nema_shaft = m3d.Manifold.cylinder(20.0, 2.5, 2.5, 36).rotate([0.0, 90.0, 0.0]).translate([84.5, 14.0, 0.0])
    nema_motor = nema_body + nema_pilot + nema_shaft

    coupler = (m3d.Manifold.cylinder(25.0, 9.5, 9.5, 48).rotate([0.0, 90.0, 0.0]).translate([84.0, 14.0, 0.0]) -
               m3d.Manifold.cylinder(27.0, 2.5, 2.5, 24).rotate([0.0, 90.0, 0.0]).translate([83.0, 14.0, 0.0]))

    screw = m3d.Manifold.cylinder(180.0, 4.0, 4.0, 36).rotate([0.0, 90.0, 0.0]).translate([105.0, 14.0, 0.0])

    flange_nut = m3d.Manifold.cylinder(3.5, 11.0, 11.0, 36).rotate([0.0, 90.0, 0.0]).translate([132.0, 14.0, 0.0])
    barrel_nut = m3d.Manifold.cylinder(11.5, 5.05, 5.05, 36).rotate([0.0, 90.0, 0.0]).translate([135.5, 14.0, 0.0])
    nut = (flange_nut + barrel_nut) - m3d.Manifold.cylinder(17.0, 4.0, 4.0, 36).rotate([0.0, 90.0, 0.0]).translate([131.0, 14.0, 0.0])

    return (nema_motor, coupler, screw, nut, p7, p8, p10, p11, p11b, p12_syringe, p13_plunger, p14_lid, p15_copper, rail1 + rail2)

# ==============================================================================
# 4. THỰC THI DỰNG VÀ XUẤT TOÀN BỘ 24 FILE STL MASTER V9
# ==============================================================================
print("\n[1/3] Đang dựng mô hình hình học 24 linh kiện CAD V9 Pro...")
p1, p2 = create_industrial_housing_v9()
(hv, drv, nano, buck, sw, trig, pot, kcd1, dc, bp) = create_electronics_v9()
(motor, coupler, screw, nut, p7, p8, p10, p11, p11b, syringe, plunger, lid, copper, rails) = create_kinematic_actuator_v9()

parts_dict = {
    '01_Vo_Mat_Tren_Part1': p1,
    '02_Vo_Mat_Duoi_Part2': p2,
    '03_Dong_Co_NEMA17': motor,
    '04_Khop_Noi_Mem': coupler,
    '05_Truc_Vit_Me_T8': screw,
    '06_Dai_Oc_Dong_T8': nut,
    '07_Con_Truot_Pittong_Part7': p7,
    '08_Gia_Do_Xy_Lanh_Part9': p8,
    '09_Ga_Dau_Kim_Part10': p10,
    '10_Dau_Sung_Cuc_Am_Part11': p11,
    '11_Vong_Ban_Cuc_Am_Part11B': p11b,
    '12_Than_Xy_Lanh': syringe,
    '13_Can_Pittong': plunger,
    '14_Nap_Mo_Nhanh_Xy_Lanh': lid,
    '15_La_Dong_Tiep_Xuc_Cao_Ap': copper,
    '16_Module_Cao_Ap_7kV': hv,
    '17_Driver_A4988': drv,
    '18_Arduino_Nano': nano,
    '19_Mach_Ha_Ap_Buck_5V': buck,
    '20_Co_Bop_Phun_Nano': trig,
    '21_Chiet_Ap_Toc_Do': pot,
    '22_Cong_Tac_Nguon_KCD1': kcd1,
    '23_Cong_Nguon_DC_12V': dc,
    '24_Nap_Day_Bang_Baseplate': bp
}

print("\n[2/3] Đang chuyển đổi sang Mesh Trimesh và xuất 24 file STL riêng biệt...")
meshes_dict = {}
for name, manifold_obj in parts_dict.items():
    mesh = m2t(manifold_obj)
    meshes_dict[name] = mesh
    stl_file = os.path.join(output_dir, f"{name}.stl")
    mesh.export(stl_file)
    print(f"  -> Đã lưu STL: {name}.stl ({len(mesh.vertices)} đỉnh, {len(mesh.faces)} tam giác)")

print("\n[3/3] Đang xuất Master Assembly toàn bộ súng (.obj có tên chi tiết, .3mf có tên chi tiết, .stl)...")

# 1. Xuất file OBJ đa chi tiết có tên rõ ràng (o <name>, g <name>, mtl)
master_obj = os.path.join(output_dir, "Sung_Phun_Nano_Master_Dong_Kin_Pro.obj")
master_mtl = os.path.join(output_dir, "Sung_Phun_Nano_Master_Dong_Kin_Pro.mtl")
mtl_filename = os.path.basename(master_mtl)

# Bảng màu đại diện cho vật liệu
part_colors = {
    '01_Vo_Mat_Tren_Part1': (0.58, 0.64, 0.72),
    '02_Vo_Mat_Duoi_Part2': (0.39, 0.45, 0.55),
    '03_Dong_Co_NEMA17': (0.12, 0.16, 0.23),
    '04_Khop_Noi_Mem': (0.80, 0.84, 0.88),
    '05_Truc_Vit_Me_T8': (0.89, 0.91, 0.94),
    '06_Dai_Oc_Dong_T8': (0.92, 0.70, 0.03),
    '07_Con_Truot_Pittong_Part7': (0.23, 0.51, 0.96),
    '08_Gia_Do_Xy_Lanh_Part9': (0.13, 0.77, 0.37),
    '09_Ga_Dau_Kim_Part10': (0.94, 0.63, 0.04),
    '10_Dau_Sung_Cuc_Am_Part11': (0.96, 0.96, 0.96),
    '11_Vong_Ban_Cuc_Am_Part11B': (0.85, 0.65, 0.13),
    '12_Than_Xy_Lanh': (0.50, 0.75, 0.95),
    '13_Can_Pittong': (0.90, 0.90, 0.90),
    '14_Nap_Mo_Nhanh_Xy_Lanh': (0.22, 0.65, 0.90),
    '15_La_Dong_Tiep_Xuc_Cao_Ap': (0.88, 0.45, 0.12),
    '16_Module_Cao_Ap_7kV': (0.85, 0.10, 0.10),
    '17_Driver_A4988': (0.85, 0.15, 0.45),
    '18_Arduino_Nano': (0.05, 0.55, 0.85),
    '19_Mach_Ha_Ap_Buck_5V': (0.10, 0.50, 0.80),
    '20_Co_Bop_Phun_Nano': (0.95, 0.60, 0.10),
    '21_Chiet_Ap_Toc_Do': (0.75, 0.75, 0.75),
    '22_Cong_Tac_Nguon_KCD1': (0.85, 0.10, 0.10),
    '23_Cong_Nguon_DC_12V': (0.10, 0.10, 0.10),
    '24_Nap_Day_Bang_Baseplate': (0.20, 0.25, 0.35)
}

# Ghi file MTL
with open(master_mtl, 'w', encoding='utf-8') as fmtl:
    fmtl.write("# Material Library for Sung Phun Nano Master Assembly\n\n")
    for name, col in part_colors.items():
        fmtl.write(f"newmtl Mat_{name}\n")
        fmtl.write(f"Kd {col[0]:.4f} {col[1]:.4f} {col[2]:.4f}\n")
        fmtl.write("Ka 0.2000 0.2000 0.2000\n")
        fmtl.write("Ks 0.5000 0.5000 0.5000\n")
        fmtl.write("Ns 32.0\n")
        fmtl.write("d 1.0\n\n")

# Ghi file OBJ với từng khối riêng biệt o <name>, g <name>
with open(master_obj, 'w', encoding='utf-8') as fobj:
    fobj.write("# ==============================================================================\n")
    fobj.write("# SUNG PHUN NANO CAO AP CAM TAY - MASTER ASSEMBLY V9 PRO\n")
    fobj.write("# Multi-body OBJ co ten day du 24 chi tiet de SolidWorks/CAD nhan dien\n")
    fobj.write("# ==============================================================================\n\n")
    fobj.write(f"mtllib {mtl_filename}\n\n")
    v_offset = 1
    for name, mesh in meshes_dict.items():
        fobj.write(f"o {name}\n")
        fobj.write(f"g {name}\n")
        fobj.write(f"usemtl Mat_{name}\n")
        for v in mesh.vertices:
            fobj.write(f"v {v[0]:.4f} {v[1]:.4f} {v[2]:.4f}\n")
        for face in mesh.faces:
            fobj.write(f"f {face[0] + v_offset} {face[1] + v_offset} {face[2] + v_offset}\n")
        v_offset += len(mesh.vertices)
        fobj.write("\n")
print(f"  -> File OBJ Master (đầy đủ tên 24 chi tiết): {master_obj}")

# 2. Xuất file 3MF Scene lưu trữ đúng tên từng chi tiết
scene_3mf = trimesh.Scene()
for name, mesh in meshes_dict.items():
    mesh.metadata['name'] = name
    scene_3mf.add_geometry(mesh, node_name=name, geom_name=name)

master_3mf = os.path.join(output_dir, "Sung_Phun_Nano_Master_Dong_Kin_Pro.3mf")
scene_3mf.export(master_3mf)
print(f"  -> File 3MF Đa Chi Tiết (đầy đủ tên 24 chi tiết): {master_3mf}")

# 3. Xuất file STL Master Assembly gộp
all_meshes = list(meshes_dict.values())
master_mesh = trimesh.util.concatenate(all_meshes)
master_stl = os.path.join(output_dir, "Sung_Phun_Nano_Master_Dong_Kin_Pro.stl")
master_mesh.export(master_stl)
print(f"  -> File STL Master Assembly: {master_stl}")

print("\n=======================================================================")
print("  HOÀN TẤT DỰNG TOÀN BỘ 24 FILE CAD MASTER V9 PRO THÀNH CÔNG!          ")
print("=======================================================================")

