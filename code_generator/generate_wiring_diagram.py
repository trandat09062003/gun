# ==============================================================================
# SƠ ĐỒ ĐẤU NỐI DÂY ĐIỆN CÔNG NGHIỆP V5 PRO - THIẾT KẾ BÁNG CẦM THÔNG MINH
# Tách rời Driver A4988 khỏi động cơ NEMA 17 | Module 7kV trong báng cầm cách nhiệt
# ==============================================================================

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch

output_dir = r"C:\Users\Public\Documents\Altium\08052026\Gun\3D_Files"
root_dir = r"C:\Users\Public\Documents\Altium\08052026\Gun"
brain_dir = r"C:\Users\DELL\.gemini\antigravity\brain\78f4d05d-c5ac-463b-a2b1-09495f8c705c"
os.makedirs(output_dir, exist_ok=True)

# Khởi tạo khung hình kích thước lớn A3 Landscape (19.2 x 12.0 inches), 250 DPI
fig, ax = plt.subplots(figsize=(19.2, 12.0), dpi=250)
fig.patch.set_facecolor('#090d16')
ax.set_facecolor('#090d16')

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

plt.rcParams['font.sans-serif'] = ['Arial', 'Segoe UI', 'DejaVu Sans']

def draw_component(x, y, w, h, title, subtitle, color_border, color_bg='#131d2e', radius=1.2):
    box = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.2,rounding_size={radius}",
                         facecolor=color_bg, edgecolor=color_border, linewidth=2.0, zorder=2)
    ax.add_patch(box)
    
    ax.text(x + w/2, y + h - 1.8, title, ha='center', va='center',
            color='#ffffff', fontsize=11, fontweight='bold', zorder=3)
    if subtitle:
        ax.text(x + w/2, y + h - 3.4, subtitle, ha='center', va='center',
                color=color_border, fontsize=8.5, fontweight='semibold', zorder=3)
    return box

def draw_pin(x, y, label, side='left', color='#94a3b8', dot_color='#38bdf8'):
    c = Circle((x, y), 0.55, facecolor=dot_color, edgecolor='#ffffff', linewidth=1.0, zorder=4)
    ax.add_patch(c)
    offset_x = 0.9 if side == 'right' else (-0.9 if side == 'left' else 0.0)
    offset_y = 0.9 if side == 'top' else (-0.9 if side == 'bottom' else 0.0)
    ha = 'left' if side == 'right' else ('right' if side == 'left' else 'center')
    va = 'center' if side in ['left', 'right'] else ('bottom' if side == 'top' else 'top')
    ax.text(x + offset_x, y + offset_y, label, ha=ha, va=va, color=color, fontsize=8.5, fontweight='bold', zorder=5)

def draw_wire(pts, color='#38bdf8', lw=2.2, ls='-', label=None, label_pos=None):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, linewidth=lw, linestyle=ls, zorder=3)
    if label and label_pos:
        ax.text(label_pos[0], label_pos[1], label, ha='center', va='center',
                color=color, fontsize=8, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.15', facecolor='#090d16', edgecolor=color, lw=0.8), zorder=6)

# Khung bản vẽ
outer_frame = FancyBboxPatch((1.0, 1.0), 98.0, 98.0, boxstyle="round,pad=0.1,rounding_size=1.0",
                             facecolor='none', edgecolor='#334155', linewidth=1.5, zorder=1)
ax.add_patch(outer_frame)

ax.text(50.0, 96.5, "SƠ ĐỒ NGUYÊN LÝ ĐIỆN TỬ V5 PRO - THIẾT KẾ BÁNG CẦM THÔNG MINH & GIẢI NHIỆT ĐỘNG CƠ",
        ha='center', va='center', color='#38bdf8', fontsize=16, fontweight='bold')
ax.text(50.0, 93.8, "Tách rời 100% Driver A4988 khỏi Động cơ NEMA 17 | Module 7kV trong báng cầm cách điện | Nguồn đáy phẳng đứng 90°",
        ha='center', va='center', color='#94a3b8', fontsize=10.5)

# ==============================================================================
# KHỐI 1: CỔNG NGUỒN DC 12V & CÔNG TẮC KCD1 (MẶT ĐÁY DƯỚI BÁNG TAY CẦM)
# ==============================================================================
draw_component(4.0, 68.0, 16.0, 18.0, "CỔNG NGUỒN 12V", "Part 23 - DC Locking M8 (Mặt Đáy)", '#0284c7')
draw_pin(19.0, 78.0, "+12V IN", 'right', '#f59e0b', '#f59e0b')
draw_pin(19.0, 72.0, "GND (0V)", 'right', '#94a3b8', '#94a3b8')

draw_component(24.0, 68.0, 14.0, 18.0, "CÔNG TẮC KCD1", "Part 22 - Bập Bênh Đỏ (Mặt Đáy)", '#ef4444')
draw_pin(25.0, 78.0, "IN", 'left', '#f59e0b', '#f59e0b')
draw_pin(37.0, 78.0, "OUT (+12V)", 'right', '#ef4444', '#ef4444')

# ==============================================================================
# KHỐI 2: MẠCH BUCK DC-DC 5V-3A (KHOANG BÁNG DƯỚI)
# ==============================================================================
draw_component(42.0, 68.0, 18.0, 18.0, "MẠCH BUCK 5V", "Part 19 - MP1584 / LM2596 (Báng Dưới)", '#10b981')
draw_pin(43.0, 78.0, "VIN (+12V)", 'left', '#ef4444', '#ef4444')
draw_pin(43.0, 72.0, "GND", 'left', '#94a3b8', '#94a3b8')
draw_pin(59.0, 78.0, "+5.0V (Clean)", 'right', '#10b981', '#10b981')
draw_pin(59.0, 72.0, "GND OUT", 'right', '#94a3b8', '#94a3b8')

# ==============================================================================
# KHỐI 3: BO ĐIỀU KHIỂN TRUNG TÂM ARDUINO NANO (KHOANG BÁNG GIỮA)
# ==============================================================================
draw_component(68.0, 48.0, 28.0, 42.0, "ARDUINO NANO (MCU)", "Part 18 - ATmega328P (Báng Giữa)", '#38bdf8')
draw_pin(69.0, 84.0, "5V (Power In)", 'left', '#10b981', '#10b981')
draw_pin(69.0, 80.0, "GND", 'left', '#94a3b8', '#94a3b8')
draw_pin(69.0, 74.0, "VIN (Raw 12V)", 'left', '#ef4444', '#ef4444')
draw_pin(69.0, 68.0, "A0 (ADC Núm Xoay)", 'left', '#eab308', '#eab308')
draw_pin(69.0, 62.0, "D2 (Ngắt Cò Bóp)", 'left', '#f97316', '#f97316')
draw_pin(69.0, 56.0, "D3 (Xung STEP)", 'left', '#a855f7', '#a855f7')
draw_pin(69.0, 52.0, "D4 (Chiều DIR)", 'left', '#ec4899', '#ec4899')

# USB Nạp Code Mặt Đáy
draw_pin(82.0, 49.0, "USB Mini/Type-C (Mặt Đáy Báng)", 'bottom', '#cbd5e1', '#38bdf8')

# ==============================================================================
# KHỐI 4: DRIVER ĐỘNG CƠ BƯỚC A4988 (KHOANG BÁNG GIỮA - TẢN NHIỆT NHÔM)
# ==============================================================================
draw_component(38.0, 12.0, 24.0, 42.0, "DRIVER STEPPER A4988", "Part 17 - Tản Nhiệt Nhôm Bạc (Báng Giữa)", '#be185d')
draw_pin(39.0, 48.0, "VMOT (+12V)", 'left', '#ef4444', '#ef4444')
draw_pin(39.0, 44.0, "GND Power", 'left', '#94a3b8', '#94a3b8')
draw_pin(39.0, 38.0, "VDD (+5V Logic)", 'left', '#10b981', '#10b981')
draw_pin(39.0, 34.0, "GND Logic", 'left', '#94a3b8', '#94a3b8')
draw_pin(39.0, 28.0, "STEP (Xung)", 'left', '#a855f7', '#a855f7')
draw_pin(39.0, 24.0, "DIR (Hướng)", 'left', '#ec4899', '#ec4899')

draw_pin(61.0, 44.0, "1A (Pha A1)", 'right', '#38bdf8', '#38bdf8')
draw_pin(61.0, 38.0, "1B (Pha A2)", 'right', '#38bdf8', '#38bdf8')
draw_pin(61.0, 32.0, "2A (Pha B1)", 'right', '#38bdf8', '#38bdf8')
draw_pin(61.0, 26.0, "2B (Pha B2)", 'right', '#38bdf8', '#38bdf8')

# ==============================================================================
# KHỐI 5: ĐỘNG CƠ BƯỚC NEMA 17 (KHOANG ĐUÔI SÚNG - ĐỘC LẬP & MÁT MẺ)
# ==============================================================================
draw_component(70.0, 10.0, 26.0, 32.0, "ĐỘNG CƠ BƯỚC NEMA 17", "Part 03 - Khoang Đuôi (Mát 100%, 3 Louvers)", '#475569')
draw_pin(71.0, 36.0, "Cuộn A1 (Đen)", 'left', '#38bdf8', '#38bdf8')
draw_pin(71.0, 30.0, "Cuộn A2 (Xanh)", 'left', '#38bdf8', '#38bdf8')
draw_pin(71.0, 24.0, "Cuộn B1 (Đỏ)", 'left', '#38bdf8', '#38bdf8')
draw_pin(71.0, 18.0, "Cuộn B2 (Vàng)", 'left', '#38bdf8', '#38bdf8')

# ==============================================================================
# KHỐI 6: MODULE CAO ÁP 7.000V (KHOANG BÁNG TRÊN - CÁCH ĐIỆN VÁCH NGĂN)
# ==============================================================================
draw_component(4.0, 12.0, 28.0, 46.0, "MODULE CAO ÁP 7kV", "Part 16 - Đúc Keo Epoxy (Khoang Báng Trên)", '#0f172a')
draw_pin(5.0, 50.0, "VCC (+12V)", 'left', '#ef4444', '#ef4444')
draw_pin(5.0, 44.0, "GND (0V)", 'left', '#94a3b8', '#94a3b8')

draw_pin(31.0, 36.0, "HV POS (+7kV)", 'right', '#f59e0b', '#f59e0b')
draw_pin(31.0, 24.0, "HV NEG (-7kV)", 'right', '#ef4444', '#ef4444')

# ==============================================================================
# KHỐI 7 & 8: CÒ BÓP MICROSWITCH & NÚM XOAY VI CHỈNH TỐC ĐỘ (CỔ SÚNG)
# ==============================================================================
draw_component(4.0, 4.0, 24.0, 6.0, "CÒ BÓP (Part 20)", "Omron SS-5GL (Vòm Cò)", '#f97316', '#1c1917', 0.8)
draw_pin(27.0, 7.0, "Chân NO -> D2 Nano", 'right', '#f97316', '#f97316')

draw_component(34.0, 4.0, 26.0, 6.0, "NÚM XOAY (Part 21)", "Chiết Áp 10k Khía Nhám (Cổ Súng)", '#eab308', '#1c1917', 0.8)
draw_pin(59.0, 7.0, "Wiper -> A0 Nano", 'right', '#eab308', '#eab308')

# ==============================================================================
# ĐƯỜNG DÂY LIÊN KẾT NGUỒN & TÍN HIỆU
# ==============================================================================
# 12V In -> KCD1 In
draw_wire([(19.0, 78.0), (25.0, 78.0)], '#f59e0b', 2.5)

# KCD1 Out -> Bus 12V Chính
draw_wire([(37.0, 78.0), (43.0, 78.0)], '#ef4444', 3.0)
draw_wire([(39.0, 78.0), (39.0, 50.0), (5.0, 50.0)], '#ef4444', 2.0, label="+12V Cao Áp", label_pos=(16.0, 52.0))
draw_wire([(39.0, 78.0), (39.0, 48.0)], '#ef4444', 2.5)

# GND Bus
draw_wire([(19.0, 72.0), (43.0, 72.0)], '#94a3b8', 2.5)
draw_wire([(21.0, 72.0), (21.0, 44.0), (5.0, 44.0)], '#94a3b8', 2.0)
draw_wire([(21.0, 44.0), (21.0, 34.0), (39.0, 34.0)], '#94a3b8', 2.0)
draw_wire([(21.0, 34.0), (21.0, 44.0), (39.0, 44.0)], '#94a3b8', 2.0)

# Buck 5V Out -> Arduino 5V In & A4988 VDD
draw_wire([(59.0, 78.0), (63.0, 78.0), (63.0, 84.0), (69.0, 84.0)], '#10b981', 2.8, label="+5.0V Logic Sạch", label_pos=(66.0, 86.0))
draw_wire([(63.0, 78.0), (63.0, 54.0), (35.0, 54.0), (35.0, 38.0), (39.0, 38.0)], '#10b981', 2.0)
draw_wire([(59.0, 72.0), (65.0, 72.0), (65.0, 80.0), (69.0, 80.0)], '#94a3b8', 2.2)

# Tín hiệu điều khiển cực ngắn Arduino -> A4988 (trong cùng lòng báng cầm)
draw_wire([(69.0, 56.0), (66.0, 56.0), (66.0, 28.0), (39.0, 28.0)], '#a855f7', 2.2, label="Xung STEP (D3)", label_pos=(52.0, 29.5))
draw_wire([(69.0, 52.0), (64.0, 52.0), (64.0, 24.0), (39.0, 24.0)], '#ec4899', 2.2, label="Hướng DIR (D4)", label_pos=(52.0, 22.5))

# 4 Dây động cơ A4988 -> NEMA 17 (qua rãnh luồn dây lên đuôi)
draw_wire([(61.0, 44.0), (65.0, 44.0), (65.0, 36.0), (71.0, 36.0)], '#38bdf8', 2.0)
draw_wire([(61.0, 38.0), (66.0, 38.0), (66.0, 30.0), (71.0, 30.0)], '#38bdf8', 2.0)
draw_wire([(61.0, 32.0), (67.0, 32.0), (67.0, 24.0), (71.0, 24.0)], '#38bdf8', 2.0)
draw_wire([(61.0, 26.0), (68.0, 26.0), (68.0, 18.0), (71.0, 18.0)], '#38bdf8', 2.0)

# Cò bóp -> Arduino D2
draw_wire([(27.0, 7.0), (63.0, 7.0), (63.0, 62.0), (69.0, 62.0)], '#f97316', 2.0)

# Núm xoay -> Arduino A0
draw_wire([(59.0, 7.0), (65.0, 7.0), (65.0, 68.0), (69.0, 68.0)], '#eab308', 2.0)

# Cao áp 7kV xuất ra đầu kim & vòng cực âm
draw_wire([(31.0, 36.0), (35.0, 36.0), (35.0, 8.0), (4.0, 8.0)], '#f59e0b', 2.5, ls='--', label="+7kV Tới Chuôi Kim (Part 15)", label_pos=(18.0, 6.0))
draw_wire([(31.0, 24.0), (33.0, 24.0), (33.0, 2.0), (4.0, 2.0)], '#ef4444', 2.5, ls='--', label="-7kV Tới Vòng Cực Âm (Part 11B)", label_pos=(18.0, 3.5))

# Chú thích bảo vệ & Khung thông số
info_box = FancyBboxPatch((68.0, 4.0), 28.0, 40.0, boxstyle="round,pad=0.2,rounding_size=1.0",
                          facecolor='#0f172a', edgecolor='#38bdf8', linewidth=1.2, zorder=2)
# Khung kỹ thuật
ax.text(82.0, 46.5, "ƯU ĐIỂM BỐ TRÍ NHIỆT V5 PRO:", ha='center', va='center', color='#38bdf8', fontsize=9.5, fontweight='bold')
ax.text(69.5, 43.5, "• Tách rời A4988 khỏi NEMA 17: Giảm 35°C", ha='left', va='center', color='#cbd5e1', fontsize=8)
ax.text(69.5, 40.5, "• Động cơ NEMA 17 độc lập, mát mẻ 100%", ha='left', va='center', color='#cbd5e1', fontsize=8)
ax.text(69.5, 37.5, "• Dây xung STEP/DIR trong báng siêu ngắn", ha='left', va='center', color='#cbd5e1', fontsize=8)
ax.text(69.5, 34.5, "• Module 7kV có vách ngăn cách điện đúc liền", ha='left', va='center', color='#cbd5e1', fontsize=8)
ax.text(69.5, 31.5, "• Nguồn đáy phẳng đứng 90° trên bàn làm việc", ha='left', va='center', color='#cbd5e1', fontsize=8)

pdf_out = os.path.join(output_dir, "So_Do_Noi_Day_Dien_Nano_Gun.pdf")
png_out = os.path.join(output_dir, "So_Do_Noi_Day_Dien_Nano_Gun.png")
root_png = os.path.join(root_dir, "So_Do_Noi_Day_Dien_Nano_Gun.png")
brain_png = os.path.join(brain_dir, "So_Do_Noi_Day_Dien_Nano_Gun.png")

plt.tight_layout()
fig.savefig(pdf_out, format='pdf', dpi=250, facecolor=fig.get_facecolor(), edgecolor='none')
fig.savefig(png_out, format='png', dpi=250, facecolor=fig.get_facecolor(), edgecolor='none')
fig.savefig(root_png, format='png', dpi=250, facecolor=fig.get_facecolor(), edgecolor='none')
fig.savefig(brain_png, format='png', dpi=250, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close(fig)

print("Đã xuất Sơ đồ nối dây Master V5 Pro thành công:")
print(" - " + pdf_out)
print(" - " + png_out)
print(" - " + root_png)
print(" - " + brain_png)
