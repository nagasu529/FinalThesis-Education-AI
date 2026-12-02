"""Generate updated 2-Box Educational Research Conceptual Framework Diagram (Figure 1.1)
Clean, professional, high-resolution (300 DPI), zero text overlap, TH Sarabun New font.
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib import font_manager

PROJECT_ROOT = "/Users/nagasu/AI-WorkingSpace/FullThesisResearch"
os.chdir(PROJECT_ROOT)

# Setup Thai font
font_path = "/Users/nagasu/Library/Fonts/THSarabunNew.ttf"
if not os.path.exists(font_path):
    font_path = "/Users/nagasu/Library/Fonts/Sarabun-Regular.ttf"
thai_font = font_manager.FontProperties(fname=font_path)

bold_font_path = "/Users/nagasu/Library/Fonts/THSarabunNew Bold.ttf"
if not os.path.exists(bold_font_path):
    bold_font_path = font_path
thai_bold = font_manager.FontProperties(fname=bold_font_path)

output_dirs = [
    "doc/02_chapters/figures",
    "latex/figures"
]
for d in output_dirs:
    os.makedirs(d, exist_ok=True)

def save_fig_to_all(fig, filename):
    for d in output_dirs:
        path = os.path.join(d, filename)
        fig.savefig(path, dpi=300, bbox_inches='tight', facecolor='white', edgecolor='none')
        print(f"Saved: {path}")

# Canvas setup
fig, ax = plt.subplots(figsize=(13.2, 8.8), dpi=300)
ax.set_xlim(0, 13.2)
ax.set_ylim(0, 8.8)
ax.axis('off')

# Title Banner
ax.text(6.6, 8.35, "กรอบแนวคิดการวิจัย (Research Conceptual Framework)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=18, color='#0f172a')

# ==============================================================================
# LEFT CONTAINER: ตัวแปรต้น (Independent Variable)
# ==============================================================================
# Outer Container: x=0.5, y=0.95, w=5.4, h=7.0
box_iv_outer = patches.FancyBboxPatch((0.5, 0.95), 5.4, 7.0, boxstyle="round,pad=0.15",
                                     ec="#2563eb", fc="#f8fafc", lw=2.0)
ax.add_patch(box_iv_outer)

# Container Title Badge
title_iv = patches.FancyBboxPatch((0.8, 7.35), 4.8, 0.65, boxstyle="round,pad=0.1",
                                  ec="#1d4ed8", fc="#dbeafe", lw=1.5)
ax.add_patch(title_iv)
ax.text(3.2, 7.68, "ตัวแปรต้น (Independent Variable)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=15, color='#1e40af')

# Card 1: AI Personas (y=5.85, h=1.35)
c1 = patches.FancyBboxPatch((0.75, 5.85), 4.9, 1.35, boxstyle="round,pad=0.08",
                            ec="#93c5fd", fc="#ffffff", lw=1.2)
ax.add_patch(c1)
ax.text(0.95, 6.95, "1. นวัตกรรมตัวช่วยการเรียนรู้ AI 3 บทบาท (AI Personas)",
        fontproperties=thai_bold, fontsize=11.5, color='#1d4ed8')
ax.text(0.95, 5.95, "• Foundation Tutor: มโนทัศน์พื้นฐาน (Explain -> Example -> Check)\n"
                    "• Technician: ตรวจเช็กกายภาพ/ความปลอดภัย (Observe -> Check -> Test)\n"
                    "• Troubleshooting Coach: สมมติฐานและสืบเสาะ (Hypothesis -> Evidence)",
        fontproperties=thai_font, fontsize=10.5, color='#1e293b', linespacing=1.25)

# Card 2: Engine & Guardrails (y=4.50, h=1.20)
c2 = patches.FancyBboxPatch((0.75, 4.50), 4.9, 1.20, boxstyle="round,pad=0.08",
                            ec="#93c5fd", fc="#ffffff", lw=1.2)
ax.add_patch(c2)
ax.text(0.95, 5.45, "2. กลไกควบคุมและสถาปัตยกรรมความปลอดภัย 5 ชั้น",
        fontproperties=thai_bold, fontsize=11.5, color='#1d4ed8')
ax.text(0.95, 4.60, "• Deterministic Persona Router: จัดสรรบทบาทตามจุดติดขัดของผู้เรียน\n"
                    "• Guardrails: สกัดกั้นการเฉลยคำตอบตรง และระงับพฤติกรรมเสี่ยง\n"
                    "• Server-level AI Denial: ตัดสิทธิ์ AI ในระยะ Baseline และ Transfer",
        fontproperties=thai_font, fontsize=10.5, color='#1e293b', linespacing=1.25)

# Card 3: APT Model & Cases (y=2.85, h=1.50)
c3 = patches.FancyBboxPatch((0.75, 2.85), 4.9, 1.50, boxstyle="round,pad=0.08",
                            ec="#93c5fd", fc="#ffffff", lw=1.2)
ax.add_patch(c3)
ax.text(0.95, 4.10, "3. รูปแบบการจัดกิจกรรมการเรียนรู้ APT Model (5 แผน 10 ชม.)",
        fontproperties=thai_bold, fontsize=11.5, color='#1d4ed8')
ax.text(0.95, 2.95, "• Assess: ประเมินพื้นฐานและวัดผลเริ่มต้น (Baseline Task)\n"
                    "• Persona-guided Solving: ฝึกแก้ปัญหากับ AI ตามกรณีศึกษาจำลอง 3 เรื่อง\n"
                    "   (1) No Display/RAM (2) DHCP/IP Failure (3) DNS Gateway Loop\n"
                    "• Transfer & Test: ประเมินการส่งผ่านทักษะสู่สถานการณ์ใหม่โดยไม่ใช้ AI",
        fontproperties=thai_font, fontsize=10.5, color='#1e293b', linespacing=1.25)

# Card 4: Monitoring Instrument (y=1.15, h=1.55)
c4 = patches.FancyBboxPatch((0.75, 1.15), 4.9, 1.55, boxstyle="round,pad=0.08",
                            ec="#f59e0b", fc="#fffbeb", lw=1.3)
ax.add_patch(c4)
ax.text(0.95, 2.45, "4. เครื่องมือมอนิเตอร์และติดตามพัฒนาการ (Formative Monitoring)",
        fontproperties=thai_bold, fontsize=11.5, color='#b45309')
ax.text(0.95, 1.25, "• แบบประเมินทักษะการแก้ปัญหา 6 มิติ (Analytic Rubric 18 คะแนน)\n"
                    "• ตรวจสอบชิ้นงานระหว่างเรียนเพื่อติดตามการเปลี่ยนแปลงของนักศึกษา\n"
                    "• ใช้คะแนนรายมิติป้อนเข้า Deterministic Router เพื่อกำกับบทบาท AI\n"
                    "• บันทึก Exit Ticket และแผงควบคุมผู้สอน (Teacher Override / Real-time)",
        fontproperties=thai_font, fontsize=10.5, color='#78350f', linespacing=1.25)


# ==============================================================================
# RIGHT CONTAINER: ตัวแปรตาม (Dependent Variable)
# ==============================================================================
# Outer Container: x=7.3, y=0.95, w=5.4, h=7.0
box_dv_outer = patches.FancyBboxPatch((7.3, 0.95), 5.4, 7.0, boxstyle="round,pad=0.15",
                                     ec="#059669", fc="#f8fafc", lw=2.0)
ax.add_patch(box_dv_outer)

# Container Title Badge
title_dv = patches.FancyBboxPatch((7.6, 7.35), 4.8, 0.65, boxstyle="round,pad=0.1",
                                  ec="#047857", fc="#d1fae5", lw=1.5)
ax.add_patch(title_dv)
ax.text(10.0, 7.68, "ตัวแปรตาม (Dependent Variable)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=15, color='#065f46')

# Card 1: 6 Dimensions Diagnostic Reasoning (y=3.85, h=3.35)
d1 = patches.FancyBboxPatch((7.55, 3.85), 4.9, 3.35, boxstyle="round,pad=0.08",
                            ec="#6ee7b7", fc="#ffffff", lw=1.2)
ax.add_patch(d1)
ax.text(7.75, 6.95, "1. ทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์และเครือข่าย",
        fontproperties=thai_bold, fontsize=11.5, color='#047857')
ax.text(7.75, 6.65, "   (Diagnostic Reasoning Skills: 6 มิติ รวม 18 คะแนน)",
        fontproperties=thai_bold, fontsize=11.0, color='#065f46')
ax.text(7.75, 4.00, "• มิติที่ 1 (Problem ID): การสังเกตและระบุอาการผิดปกติอย่างครบถ้วน\n"
                    "• มิติที่ 2 (Hypothesis): การตั้งสมมติฐานสาเหตุที่เป็นไปได้ตามหลักการ\n"
                    "• มิติที่ 3 (Testing Plan): การวางแผนและดำเนินการทดสอบที่ปลอดภัย\n"
                    "• มิติที่ 4 (Evidence): การรวบรวม ตีความ และเชื่อมโยงหลักฐานเชิงประจักษ์\n"
                    "• มิติที่ 5 (Decision): การตัดสินใจแก้ปัญหาตรงจุดและกำจัดสาเหตุรากเหง้า\n"
                    "• มิติที่ 6 (Verification): การตรวจยืนยันความสมบูรณ์และสรุปผลเชิงระบบ\n\n"
                    "* เกณฑ์ความสำเร็จ: นักศึกษาร้อยละ 70 มีคะแนนผ่านระดับ 2 (น่าพอใจ) ขึ้นไป",
        fontproperties=thai_font, fontsize=10.5, color='#1e293b', linespacing=1.25)

# Card 2: Transfer of Learning (y=1.15, h=2.50)
d2 = patches.FancyBboxPatch((7.55, 1.15), 4.9, 2.50, boxstyle="round,pad=0.08",
                            ec="#6ee7b7", fc="#ffffff", lw=1.2)
ax.add_patch(d2)
ax.text(7.75, 3.35, "2. ความสามารถในการถ่ายโอนการเรียนรู้สู่สถานการณ์ใหม่",
        fontproperties=thai_bold, fontsize=11.5, color='#047857')
ax.text(7.75, 3.05, "   (Transfer of Learning: Far Transfer Task)",
        fontproperties=thai_bold, fontsize=11.0, color='#065f46')
ax.text(7.75, 1.30, "• ความสามารถในการนำกระบวนการวินิจฉัย 6 ขั้นตอนไปประยุกต์ใช้\n"
                    "   กับกรณีปัญหาใหม่ที่ไม่เคยฝึกปฏิบัติมาก่อน (Transfer Task)\n"
                    "• การปฏิบัติงานอย่างเป็นอิสระ: สามารถวิเคราะห์ วางแผน และตัดสินใจ\n"
                    "   ได้ด้วยตนเองอย่างถูกต้องและปลอดภัยโดยปราศจากการช่วยเหลือจาก AI\n\n"
                    "* เกณฑ์ความสำเร็จ: นักศึกษาร้อยละ 70 มีคะแนนผ่านเกณฑ์การถ่ายโอน",
        fontproperties=thai_font, fontsize=10.5, color='#1e293b', linespacing=1.25)


# ==============================================================================
# CENTER CONNECTING ARROW & PROCESS BADGE
# ==============================================================================
arrow = patches.FancyArrowPatch((6.05, 4.45), (7.15, 4.45),
                                arrowstyle='simple,head_width=13,head_length=15',
                                color='#3b82f6', lw=1.5)
ax.add_patch(arrow)

# Center Process Badge
proc_box = patches.FancyBboxPatch((5.95, 4.75), 1.3, 1.6, boxstyle="round,pad=0.1",
                                  ec="#94a3b8", fc="#ffffff", lw=1.3)
ax.add_patch(proc_box)
ax.text(6.6, 5.95, "การจัดกิจกรรม\nการเรียนรู้",
        ha='center', va='center', fontproperties=thai_bold, fontsize=10.5, color='#1e293b')
ax.text(6.6, 5.15, "ผ่านกระบวนการ\nCAR 2 วงจร\n(PAOR)\nและทฤษฎี\nScaffolding",
        ha='center', va='center', fontproperties=thai_font, fontsize=9.5, color='#475569', linespacing=1.15)


# ==============================================================================
# BOTTOM CONTEXT BANNER
# ==============================================================================
banner = patches.FancyBboxPatch((0.5, 0.20), 12.2, 0.60, boxstyle="round,pad=0.1",
                                ec="#cbd5e1", fc="#f1f5f9", lw=1.2)
ax.add_patch(banner)
ax.text(6.6, 0.50, "บริบทและกลุ่มเป้าหมาย: นักศึกษาหลักสูตรครุศาสตรบัณฑิต สาขาวิชาคอมพิวเตอร์ศึกษา ชั้นปีที่ 2 มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา (N = 20 คน) รายวิชา ED 28203",
        ha='center', va='center', fontproperties=thai_bold, fontsize=11.5, color='#334155')

plt.tight_layout()
save_fig_to_all(fig, "fig_1_1_conceptual_framework.png")
plt.close()
print("Figure 1.1 2-Box framework successfully generated!")
