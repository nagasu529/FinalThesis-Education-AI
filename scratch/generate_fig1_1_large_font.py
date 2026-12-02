import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib import font_manager

PROJECT_ROOT = "/Users/nagasu/AI-WorkingSpace/FullThesisResearch"
os.chdir(PROJECT_ROOT)

font_path = "/Users/nagasu/Library/Fonts/THSarabunNew.ttf"
if not os.path.exists(font_path):
    font_path = "/Users/nagasu/Library/Fonts/Sarabun-Regular.ttf"
thai_font = font_manager.FontProperties(fname=font_path)

bold_font_path = "/Users/nagasu/Library/Fonts/THSarabunNew Bold.ttf"
if not os.path.exists(bold_font_path):
    bold_font_path = font_path
thai_bold = font_manager.FontProperties(fname=bold_font_path)

# Canvas: 11 x 7.2 inches, but with LARGE fonts (14-22pt)
fig, ax = plt.subplots(figsize=(11.5, 7.8), dpi=300)
ax.set_xlim(0, 11.5)
ax.set_ylim(0, 7.8)
ax.axis('off')

# Title Banner
ax.text(5.75, 7.4, "กรอบแนวคิดการวิจัย (Research Conceptual Framework)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=20, color='#0f172a')

# LEFT: ตัวแปรต้น (Independent Variable)
# Outer box
box_iv = patches.FancyBboxPatch((0.4, 0.9), 4.8, 6.1, boxstyle="round,pad=0.12",
                                ec="#2563eb", fc="#f8fafc", lw=2.5)
ax.add_patch(box_iv)

# Title Badge
t_iv = patches.FancyBboxPatch((0.6, 6.4), 4.4, 0.7, boxstyle="round,pad=0.08",
                              ec="#1d4ed8", fc="#dbeafe", lw=1.8)
ax.add_patch(t_iv)
ax.text(2.8, 6.75, "ตัวแปรต้น (Independent Variable)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=17, color='#1e40af')

# Card 1: นวัตกรรม AI Personas
c1 = patches.FancyBboxPatch((0.6, 5.0), 4.4, 1.25, boxstyle="round,pad=0.08",
                            ec="#93c5fd", fc="#ffffff", lw=1.5)
ax.add_patch(c1)
ax.text(0.8, 5.95, "1. ตัวช่วยการเรียนรู้ AI 3 บทบาท (AI Personas)",
        fontproperties=thai_bold, fontsize=14.5, color='#1d4ed8')
ax.text(0.8, 5.25, "• Foundation Tutor: อธิบายมโนทัศน์พื้นฐาน\n"
                    "• Technician: ฝึกสังเกตและตรวจเช็กตามความปลอดภัย\n"
                    "• Troubleshooting Coach: ฝึกตั้งสมมติฐานและสืบเสาะ",
        fontproperties=thai_font, fontsize=13.5, color='#1e293b', linespacing=1.2)

# Card 2: สถาปัตยกรรม 5 ชั้น
c2 = patches.FancyBboxPatch((0.6, 3.6), 4.4, 1.25, boxstyle="round,pad=0.08",
                            ec="#93c5fd", fc="#ffffff", lw=1.5)
ax.add_patch(c2)
ax.text(0.8, 4.55, "2. กลไกควบคุมและสถาปัตยกรรมความปลอดภัย",
        fontproperties=thai_bold, fontsize=14.5, color='#1d4ed8')
ax.text(0.8, 3.85, "• Deterministic Router: จัดสรรบทบาทตามจุดติดขัด\n"
                    "• Safety Guardrails: สกัดกั้นการเฉลยคำตอบตรงและ Zero PII\n"
                    "• Server-level Denial: ระงับการใช้ AI ในช่วงวัดผล",
        fontproperties=thai_font, fontsize=13.5, color='#1e293b', linespacing=1.2)

# Card 3: รูปแบบกิจกรรม APT Model
c3 = patches.FancyBboxPatch((0.6, 2.2), 4.4, 1.25, boxstyle="round,pad=0.08",
                            ec="#93c5fd", fc="#ffffff", lw=1.5)
ax.add_patch(c3)
ax.text(0.8, 3.15, "3. รูปแบบกิจกรรมการเรียนรู้ APT Model (10 ชม.)",
        fontproperties=thai_bold, fontsize=14.5, color='#1d4ed8')
ax.text(0.8, 2.45, "• Assess: ประเมินทักษะตั้งต้นเพื่อกำหนดบทบาท AI\n"
                    "• Persona-guided Solving: ฝึกแก้ปัญหา 3 กรณีศึกษา\n"
                    "• Transfer & Test: ทดสอบการถ่ายโอนสู่โจทย์ใหม่",
        fontproperties=thai_font, fontsize=13.5, color='#1e293b', linespacing=1.2)

# Card 4: เครื่องมือมอนิเตอร์
c4 = patches.FancyBboxPatch((0.6, 1.05), 4.4, 1.0, boxstyle="round,pad=0.08",
                            ec="#93c5fd", fc="#ffffff", lw=1.5)
ax.add_patch(c4)
ax.text(0.8, 1.75, "4. เครื่องมือมอนิเตอร์และกำกับชั้นเรียน",
        fontproperties=thai_bold, fontsize=14.5, color='#1d4ed8')
ax.text(0.8, 1.25, "• แบบประเมินทักษะ 6 มิติ (Rubric) และ Exit Ticket\n"
                    "• แผงควบคุมผู้สอนแบบ Real-time และ Teacher Override",
        fontproperties=thai_font, fontsize=13.5, color='#1e293b', linespacing=1.2)


# RIGHT: ตัวแปรตาม (Dependent Variable)
box_dv = patches.FancyBboxPatch((6.3, 0.9), 4.8, 6.1, boxstyle="round,pad=0.12",
                                ec="#059669", fc="#f0fdf4", lw=2.5)
ax.add_patch(box_dv)

# Title Badge
t_dv = patches.FancyBboxPatch((6.5, 6.4), 4.4, 0.7, boxstyle="round,pad=0.08",
                              ec="#047857", fc="#d1fae5", lw=1.8)
ax.add_patch(t_dv)
ax.text(8.7, 6.75, "ตัวแปรตาม (Dependent Variable)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=17, color='#065f46')

# Card DV 1: ทักษะ 6 มิติ
d1 = patches.FancyBboxPatch((6.5, 3.4), 4.4, 2.85, boxstyle="round,pad=0.08",
                            ec="#6ee7b7", fc="#ffffff", lw=1.5)
ax.add_patch(d1)
ax.text(6.7, 5.95, "1. ทักษะการวิเคราะห์และแก้ปัญหา (Diagnostic Skills)",
        fontproperties=thai_bold, fontsize=14.5, color='#047857')
ax.text(6.7, 5.65, "   (ประเมินตามเกณฑ์รูบริก 6 มิติ รวม 18 คะแนน)",
        fontproperties=thai_bold, fontsize=13.0, color='#065f46')
ax.text(6.7, 3.55, "• มิติที่ 1: การระบุปัญหาและสังเกตอาการผิดปกติ\n"
                    "• มิติที่ 2: การตั้งสมมติฐานเชิงเหตุผลตามหลักการ\n"
                    "• มิติที่ 3: การวางแผนตรวจเช็กและมาตรการความปลอดภัย\n"
                    "• มิติที่ 4: การรวบรวมและตีความหลักฐานเชิงประจักษ์\n"
                    "• มิติที่ 5: การตัดสินใจแก้ปัญหาตรงจุดกำจัดรากเหง้า\n"
                    "• มิติที่ 6: การตรวจยืนยันความสมบูรณ์และสรุปผล\n\n"
                    "*(เกณฑ์ผ่าน: นักศึกษาร้อยละ 70 ผ่านระดับ 2 ขึ้นไปครบทุกมิติ)",
        fontproperties=thai_font, fontsize=13.5, color='#1e293b', linespacing=1.25)

# Card DV 2: Far Transfer
d2 = patches.FancyBboxPatch((6.5, 1.05), 4.4, 2.2, boxstyle="round,pad=0.08",
                            ec="#6ee7b7", fc="#ffffff", lw=1.5)
ax.add_patch(d2)
ax.text(6.7, 2.95, "2. ความสามารถในการถ่ายโอนการเรียนรู้สู่สถานการณ์ใหม่",
        fontproperties=thai_bold, fontsize=14.5, color='#047857')
ax.text(6.7, 2.65, "   (Transfer of Learning: Far Transfer Task)",
        fontproperties=thai_bold, fontsize=13.0, color='#065f46')
ax.text(6.7, 1.25, "• การนำกระบวนการคิด 6 มิติ ไปใช้กับโจทย์ปัญหาใหม่\n"
                    "• ความเป็นอิสระในการปฏิบัติงานโดยปราศจาก AI\n\n"
                    "*(เกณฑ์ผ่าน: นักศึกษาร้อยละ 70 ผ่านเกณฑ์ระดับน่าพอใจ)",
        fontproperties=thai_font, fontsize=13.5, color='#1e293b', linespacing=1.25)


# CENTER ARROW & BADGE
arrow = patches.FancyArrowPatch((5.25, 4.0), (6.25, 4.0),
                                arrowstyle='simple,head_width=14,head_length=16',
                                color='#3b82f6', lw=1.5)
ax.add_patch(arrow)

proc_box = patches.FancyBboxPatch((5.25, 4.3), 1.0, 1.6, boxstyle="round,pad=0.08",
                                  ec="#94a3b8", fc="#ffffff", lw=1.5)
ax.add_patch(proc_box)
ax.text(5.75, 5.5, "การทดลอง", ha='center', va='center', fontproperties=thai_bold, fontsize=13.0, color='#1e293b')
ax.text(5.75, 4.85, "การจัดการ\nเรียนรู้ด้วย\nAI Persona", ha='center', va='center', fontproperties=thai_font, fontsize=12.0, color='#334155', linespacing=1.15)


# BOTTOM CONTEXT BANNER
banner = patches.FancyBboxPatch((0.4, 0.15), 10.7, 0.6, boxstyle="round,pad=0.08",
                                ec="#cbd5e1", fc="#f1f5f9", lw=1.5)
ax.add_patch(banner)
ax.text(5.75, 0.45, "กลุ่มเป้าหมาย: นักศึกษาชั้นปีที่ 2 สาขาคอมพิวเตอร์ศึกษา มรภ.บ้านสมเด็จเจ้าพระยา (N = 20 คน) รายวิชา ED 28203",
        ha='center', va='center', fontproperties=thai_bold, fontsize=14.0, color='#334155')

plt.tight_layout()
output_paths = ["doc/02_chapters/figures/fig_1_1_conceptual_framework.png", "latex/figures/fig_1_1_conceptual_framework.png"]
for p in output_paths:
    fig.savefig(p, dpi=300, bbox_inches='tight', facecolor='white', edgecolor='none')
    print("Saved:", p)
plt.close()
