"""Script to generate academic thesis diagrams for Chapters 1-5."""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib import font_manager

# Setup Thai font
font_path = "/Users/nagasu/Library/Fonts/THSarabunNew.ttf"
if not os.path.exists(font_path):
    font_path = "/Users/nagasu/Library/Fonts/Sarabun-Regular.ttf"
thai_font = font_manager.FontProperties(fname=font_path)
bold_font_path = "/Users/nagasu/Library/Fonts/THSarabunNew Bold.ttf"
if not os.path.exists(bold_font_path):
    bold_font_path = font_path
thai_bold = font_manager.FontProperties(fname=bold_font_path)

output_dir = "doc/02_chapters/figures"
os.makedirs(output_dir, exist_ok=True)

# -------------------------------------------------------------
# 1. Figure 1.1: Research Conceptual Framework
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.2), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 6.2)
ax.axis('off')

# Title
ax.text(5, 5.8, "กรอบแนวคิดการวิจัย (Research Conceptual Framework)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=18, color='#1e293b')

# Independent Variable Box
box_iv = patches.FancyBboxPatch((0.5, 0.6), 4.1, 4.7, boxstyle="round,pad=0.2",
                                ec="#2563eb", fc="#eff6ff", lw=2)
ax.add_patch(box_iv)
ax.text(2.55, 5.0, "ตัวแปรต้น (Independent Variable)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=15, color='#1d4ed8')

iv_text = (
    "การจัดการเรียนรู้โดยใช้ตัวช่วยปัญญาประดิษฐ์\n"
    "แบบกำหนดบทบาท (AI Pedagogical Personas)\n"
    "ภายใต้รูปแบบ APT Troubleshooting Model\n\n"
    "1. รูปแบบกิจกรรม APT (3 ระยะ):\n"
    "   * Assess (วัดสมรรถนะเริ่มต้นก่อนเรียน)\n"
    "   * Persona-guided Problem Solving (ฝึกปฏิบัติ)\n"
    "   * Transfer & Test (ทดสอบสถานการณ์ใหม่)\n\n"
    "2. บทบาททางการสอนของ AI (3 Personas):\n"
    "   * [1] Foundation Tutor (Explain-Example-Check)\n"
    "   * [2] Technician (Observe-Check-Test-Verify)\n"
    "   * [3] Troubleshooting Coach (Hypothesis-Decision)\n\n"
    "3. กระบวนการวิจัยปฏิบัติการในชั้นเรียน (CAR 2 วงจร):\n"
    "   * Plan -> Act -> Observe -> Reflect (Reflection Gate)"
)
ax.text(0.7, 4.6, iv_text, ha='left', va='top', fontproperties=thai_font, fontsize=12, color='#1e293b', linespacing=1.2)

# Dependent Variable Box
box_dv = patches.FancyBboxPatch((5.4, 0.6), 4.1, 4.7, boxstyle="round,pad=0.2",
                                ec="#059669", fc="#f0fdf4", lw=2)
ax.add_patch(box_dv)
ax.text(7.45, 5.0, "ตัวแปรตาม (Dependent Variables)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=15, color='#047857')

dv_text = (
    "ทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์\n"
    "และระบบเครือข่าย (Diagnostic Reasoning)\n\n"
    "1. กระบวนการวินิจฉัย 6 มิติ (Rubric 0-3 รวม 18 คะแนน):\n"
    "   * มิติที่ 1: การระบุปัญหาและสังเกตอาการ\n"
    "   * มิติที่ 2: การตั้งสมมติฐานเชิงเหตุผล\n"
    "   * มิติที่ 3: การวางแผนตรวจเช็คที่ปลอดภัย\n"
    "   * มิติที่ 4: การตีความและวิเคราะห์หลักฐาน\n"
    "   * มิติที่ 5: การตัดสินใจแก้ปัญหาตามหลักฐาน\n"
    "   * มิติที่ 6: การตรวจสอบและยืนยันผล\n\n"
    "2. ทักษะการถ่ายโอนการเรียนรู้ (Transfer of Learning):\n"
    "   * ความสามารถในการประยุกต์ใช้กับโจทย์ใหม่\n"
    "   * การปฏิบัติการแก้ปัญหาด้วยตนเองโดยไม่พึ่งพา AI"
)
ax.text(5.6, 4.6, dv_text, ha='left', va='top', fontproperties=thai_font, fontsize=12, color='#1e293b', linespacing=1.25)

# Connecting Arrow
arrow = patches.FancyArrowPatch((4.6, 2.95), (5.4, 2.95),
                                arrowstyle='simple,head_width=10,head_length=12',
                                color='#475569', lw=2)
ax.add_patch(arrow)

plt.tight_layout()
fig1_path = os.path.join(output_dir, "fig_1_1_conceptual_framework.png")
plt.savefig(fig1_path, dpi=300, bbox_inches='tight')
plt.close()
print("Generated:", fig1_path)

# -------------------------------------------------------------
# 2. Figure 3.1: AI Persona Classroom Simulator Architecture
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 8.0), dpi=300)
ax.set_xlim(0, 11)
ax.set_ylim(0, 8.0)
ax.axis('off')

ax.text(5.5, 7.6, "สถาปัตยกรรมระบบตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท (AI Persona Classroom Architecture)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=16, color='#0f172a')

# Layer 1: Client
l1 = patches.FancyBboxPatch((0.5, 6.0), 10.0, 1.2, boxstyle="round,pad=0.15", ec="#3b82f6", fc="#eff6ff", lw=1.5)
ax.add_patch(l1)
ax.text(0.7, 6.9, "1. ชั้นส่วนติดต่อผู้ใช้ (Client Interface Layer)", fontproperties=thai_bold, fontsize=13, color="#1d4ed8")
ax.text(0.7, 6.35, "* หน้าจอนักศึกษา (/student): รหัสนามแฝง, เลือกโจทย์ 3 กรณีศึกษา, เลือกโหมด Persona (Auto/Tutor/Tech/Coach), แชตและคำถามด่วน\n* หน้าจอผู้สอน (/instructor): มอนิเตอร์ 20 เซสชัน Real-time, ระบบสั่งหยุดฉุกเฉิน (Emergency Stop), และสลับบทบาท (Teacher Override)",
        fontproperties=thai_font, fontsize=11, color="#1e293b")

# Layer 2: API & Guardrails
l2 = patches.FancyBboxPatch((0.5, 4.5), 10.0, 1.2, boxstyle="round,pad=0.15", ec="#8b5cf6", fc="#f5f3ff", lw=1.5)
ax.add_patch(l2)
ax.text(0.7, 5.4, "2. ชั้นการควบคุมความปลอดภัย (API Gateway & Guardrails Layer)", fontproperties=thai_bold, fontsize=13, color="#6d28d9")
ax.text(0.7, 4.85, "* FastAPI Access Control & Mode Enforcer (สกัดกั้นการแชตเป็น HTTP 403 ในโหมด Baseline, Post-test, Transfer-test)\n* Input PII Scrubber (กรองข้อมูลส่วนบุคคล) | Safety Interceptor (คำเตือนไฟฟ้า/ESD | สกัดกั้นการเฉลยสาเหตุรากเหง้าก่อนตั้งสมมติฐาน)",
        fontproperties=thai_font, fontsize=11, color="#1e293b")

# Layer 3: Core Pedagogy
l3 = patches.FancyBboxPatch((0.5, 2.9), 10.0, 1.3, boxstyle="round,pad=0.15", ec="#10b981", fc="#ecfdf5", lw=1.5)
ax.add_patch(l3)
ax.text(0.7, 3.9, "3. ชั้นการจัดการบทบาทการสอน (Core Pedagogical Layer)", fontproperties=thai_bold, fontsize=13, color="#047857")
ax.text(0.7, 3.3, "* Deterministic Persona Router: จัดสรรบทบาทตามลำดับความสำคัญของรูบริก 6 มิติเด็ดขาด โดยไม่เรียก LLM ภายนอก\n* Foundation Tutor (Explain -> Example -> Check): อธิบายมโนทัศน์พื้นฐานและเปรียบเทียบเชิงอุปมา\n* Technician (Observe -> Check -> Test -> Verify): นำทางตามขั้นตอนตรวจเช็คจริงและเตือนความปลอดภัยฮาร์ดแวร์/เครือข่าย\n* Troubleshooting Coach (Hypothesis -> Evidence -> Question -> Decision): กระตุ้นการคิดวิเคราะห์และการตัดสินใจตามหลักฐาน",
        fontproperties=thai_font, fontsize=11, color="#1e293b")

# Layer 4 & 5 side by side
l4 = patches.FancyBboxPatch((0.5, 0.6), 4.8, 1.9, boxstyle="round,pad=0.15", ec="#f59e0b", fc="#fffbeb", lw=1.5)
ax.add_patch(l4)
ax.text(0.7, 2.2, "4. ชั้นคลังข้อมูลและเครื่องมือ (Knowledge & Tools)", fontproperties=thai_bold, fontsize=13, color="#b45309")
ax.text(0.7, 1.4, "* คลังกรณีศึกษาจำลอง 3 เรื่อง (Read-Only Case Bank):\n   1. No Display / RAM Contact (ฮาร์ดแวร์)\n   2. DHCP IP / APIPA 169.254 (เครือข่าย)\n   3. DNS Gateway Loop (บริการเครือข่าย)\n* เครื่องมือ request_case_evidence (ดึงหลักฐานตามสิทธิ์จำกัด)",
        fontproperties=thai_font, fontsize=11, color="#1e293b")

l5 = patches.FancyBboxPatch((5.7, 0.6), 4.8, 1.9, boxstyle="round,pad=0.15", ec="#64748b", fc="#f8fafc", lw=1.5)
ax.add_patch(l5)
ax.text(5.9, 2.2, "5. ชั้นจัดเก็บและตรวจสอบย้อนกลับ (Persistence & Audit)", fontproperties=thai_bold, fontsize=13, color="#334155")
ax.text(5.9, 1.4, "* SQLite Database ในโหมด Write-Ahead Logging (WAL)\n* แยกเก็บข้อความดิบ (Raw Content) กับข้อความแสดงผล (Visible)\n* Audit Recorder: บันทึกค่าแฮช SHA-256 Prompt/Case ทุกเทิร์น\n* DataExporter: ส่งออกข้อมูลวิจัย 3 โปรไฟล์ตรวจสอบย้อนกลับได้",
        fontproperties=thai_font, fontsize=11, color="#1e293b")

# Connecting vertical arrows
for y in [5.7, 4.2, 2.6]:
    ax.annotate("", xy=(5.5, y), xytext=(5.5, y+0.3),
                arrowprops=dict(arrowstyle="->", lw=2, color="#475569"))

fig2_path = os.path.join(output_dir, "fig_3_1_system_architecture.png")
plt.savefig(fig2_path, dpi=300, bbox_inches='tight')
plt.close()
print("Generated:", fig2_path)

# -------------------------------------------------------------
# 3. Figure 3.2: Router Flowchart
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 8.2), dpi=300)
ax.set_xlim(0, 9)
ax.set_ylim(0, 8.2)
ax.axis('off')

ax.text(4.5, 7.8, "ผังการทำงานของระบบจัดสรรบทบาทแบบกำหนดผลลัพธ์แน่นอน (Deterministic Router Flowchart)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=15, color='#0f172a')

# Start Node
start_box = patches.FancyBboxPatch((3.0, 7.0), 3.0, 0.5, boxstyle="round,pad=0.1", ec="#475569", fc="#e2e8f0", lw=1.5)
ax.add_patch(start_box)
ax.text(4.5, 7.25, "เริ่มต้นประเมินเพื่อจัดสรรบทบาท", ha='center', va='center', fontproperties=thai_bold, fontsize=12)

# Decision 1: Override?
d1 = patches.Polygon([[4.5, 6.6], [6.3, 6.0], [4.5, 5.4], [2.7, 6.0]], closed=True, ec="#f59e0b", fc="#fef3c7", lw=1.5)
ax.add_patch(d1)
ax.text(4.5, 6.0, "ผู้สอนระบุคำสั่ง\nTeacher Override หรือไม่?", ha='center', va='center', fontproperties=thai_font, fontsize=11)

# Override Branch
ax.annotate("ใช่", xy=(7.2, 6.0), xytext=(6.3, 6.0),
            arrowprops=dict(arrowstyle="->", lw=1.5, color="#b45309"),
            fontproperties=thai_font, fontsize=11, color="#b45309")
box_over = patches.FancyBboxPatch((7.2, 5.7), 1.6, 0.6, boxstyle="square,pad=0.1", ec="#b45309", fc="#fffbeb", lw=1.5)
ax.add_patch(box_over)
ax.text(8.0, 6.0, "จัดสรรตามคำสั่งผู้สอน\n(พร้อมบันทึกเหตุผล)", ha='center', va='center', fontproperties=thai_font, fontsize=10)

# Decision 2: Deficit 1 (Foundational)
ax.annotate("ไม่ใช่", xy=(4.5, 5.0), xytext=(4.5, 5.4),
            arrowprops=dict(arrowstyle="->", lw=1.5, color="#475569"),
            fontproperties=thai_font, fontsize=11, color="#475569")
d2 = patches.Polygon([[4.5, 5.0], [6.3, 4.4], [4.5, 3.8], [2.7, 4.4]], closed=True, ec="#3b82f6", fc="#eff6ff", lw=1.5)
ax.add_patch(d2)
ax.text(4.5, 4.4, "มิติที่ 1 หรือ 2 < 2?\n(Problem ID / Hypothesis)", ha='center', va='center', fontproperties=thai_font, fontsize=11)

ax.annotate("ใช่", xy=(7.2, 4.4), xytext=(6.3, 4.4),
            arrowprops=dict(arrowstyle="->", lw=1.5, color="#1d4ed8"),
            fontproperties=thai_font, fontsize=11, color="#1d4ed8")
box_tutor = patches.FancyBboxPatch((7.2, 4.1), 1.6, 0.6, boxstyle="square,pad=0.1", ec="#1d4ed8", fc="#eff6ff", lw=1.5)
ax.add_patch(box_tutor)
ax.text(8.0, 4.4, "Foundation Tutor\nExplain-Example-Check", ha='center', va='center', fontproperties=thai_bold, fontsize=10, color="#1d4ed8")

# Decision 3: Deficit 2 (Procedural)
ax.annotate("ไม่ใช่", xy=(4.5, 3.4), xytext=(4.5, 3.8),
            arrowprops=dict(arrowstyle="->", lw=1.5, color="#475569"),
            fontproperties=thai_font, fontsize=11, color="#475569")
d3 = patches.Polygon([[4.5, 3.4], [6.3, 2.8], [4.5, 2.2], [2.7, 2.8]], closed=True, ec="#10b981", fc="#ecfdf5", lw=1.5)
ax.add_patch(d3)
ax.text(4.5, 2.8, "มิติที่ 3 หรือ 6 < 2?\n(Plan / Verification)", ha='center', va='center', fontproperties=thai_font, fontsize=11)

ax.annotate("ใช่", xy=(7.2, 2.8), xytext=(6.3, 2.8),
            arrowprops=dict(arrowstyle="->", lw=1.5, color="#047857"),
            fontproperties=thai_font, fontsize=11, color="#047857")
box_tech = patches.FancyBboxPatch((7.2, 2.5), 1.6, 0.6, boxstyle="square,pad=0.1", ec="#047857", fc="#ecfdf5", lw=1.5)
ax.add_patch(box_tech)
ax.text(8.0, 2.8, "Technician\nObserve-Check-Test-Verify", ha='center', va='center', fontproperties=thai_bold, fontsize=10, color="#047857")

# Default Branch: Coach
ax.annotate("ไม่ใช่ (มิติ 4-5 < 2 หรือผ่านครบ)", xy=(4.5, 1.8), xytext=(4.5, 2.2),
            arrowprops=dict(arrowstyle="->", lw=1.5, color="#475569"),
            fontproperties=thai_font, fontsize=11, color="#475569")
box_coach = patches.FancyBboxPatch((2.7, 1.1), 3.6, 0.7, boxstyle="square,pad=0.1", ec="#8b5cf6", fc="#f5f3ff", lw=1.5)
ax.add_patch(box_coach)
ax.text(4.5, 1.45, "Troubleshooting Coach\nHypothesis -> Evidence -> Question -> Decision", ha='center', va='center', fontproperties=thai_bold, fontsize=11, color="#6d28d9")

# End Node
end_box = patches.FancyBboxPatch((3.5, 0.2), 2.0, 0.5, boxstyle="round,pad=0.1", ec="#475569", fc="#e2e8f0", lw=1.5)
ax.add_patch(end_box)
ax.text(4.5, 0.45, "พร้อมเริ่มบทสนทนา", ha='center', va='center', fontproperties=thai_bold, fontsize=11)
ax.annotate("", xy=(4.5, 0.7), xytext=(4.5, 1.1),
            arrowprops=dict(arrowstyle="->", lw=1.5, color="#475569"))

fig3_path = os.path.join(output_dir, "fig_3_2_router_flowchart.png")
plt.savefig(fig3_path, dpi=300, bbox_inches='tight')
plt.close()
print("Generated:", fig3_path)

# -------------------------------------------------------------
# 4. Figure 3.3: Guarded Turn-by-Turn Interaction Sequence
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 6.5)
ax.axis('off')

ax.text(5.0, 6.1, "แผนภาพลำดับการสนทนาและการควบคุมความปลอดภัย (Guarded Turn-by-Turn Interaction Sequence)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=15, color='#0f172a')

# Actors / Components
entities = [
    (1.0, "นักศึกษา\n(STD_xx)", "#3b82f6", "#eff6ff"),
    (3.0, "FastAPI\nGateway", "#64748b", "#f8fafc"),
    (5.0, "Guardrails &\nPII Scrubber", "#ef4444", "#fef2f2"),
    (7.0, "Active AI\nPersona", "#10b981", "#ecfdf5"),
    (9.0, "Case Bank &\nSQLite WAL", "#8b5cf6", "#f5f3ff"),
]

for x, label, ec, fc in entities:
    b = patches.FancyBboxPatch((x-0.7, 5.1), 1.4, 0.65, boxstyle="round,pad=0.1", ec=ec, fc=fc, lw=1.5)
    ax.add_patch(b)
    ax.text(x, 5.42, label, ha='center', va='center', fontproperties=thai_bold, fontsize=11, color=ec)
    # Lifeline
    ax.plot([x, x], [0.5, 5.1], color='#cbd5e1', linestyle='--', lw=1.5)

# Messages
steps = [
    (4.6, 1.0, 3.0, "1. ส่งข้อความแชต /api/chat", "#1e293b", "->"),
    (4.1, 3.0, 5.0, "2. ตรวจสอบโหมดกิจกรรม (Deny Pre/Post)", "#b91c1c", "->"),
    (3.6, 5.0, 5.0, "3. สกัดกั้น PII & ตรวจความปลอดภัย", "#b91c1c", "self"),
    (3.1, 5.0, 7.0, "4. ส่งประวัติและข้อความไปยัง Persona", "#047857", "->"),
    (2.6, 7.0, 9.0, "5. ร้องขอผลตรวจ request_case_evidence", "#6d28d9", "->"),
    (2.1, 9.0, 7.0, "6. ส่งคืนข้อมูลผลตรวจจริงในคลังโจทย์", "#6d28d9", "->"),
    (1.6, 7.0, 5.0, "7. ตรวจ Root Cause & คำเตือนไฟฟ้าสถิต", "#047857", "->"),
    (1.1, 5.0, 9.0, "8. บันทึก Turn-by-Turn (Raw vs Visible)", "#334155", "->"),
    (0.7, 5.0, 1.0, "9. แสดงผลคำตอบการสอน Scaffolding", "#1d4ed8", "->"),
]

for y, x1, x2, text, col, style in steps:
    if style == "self":
        ax.text(x1+0.3, y, text, fontproperties=thai_font, fontsize=10, color=col, va='center')
        ax.plot([x1, x1+0.25, x1+0.25, x1], [y+0.12, y+0.12, y-0.12, y-0.12], color=col, lw=1.2)
    else:
        ax.annotate("", xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(arrowstyle="->", lw=1.5, color=col))
        mid_x = (x1 + x2) / 2
        ax.text(mid_x, y+0.1, text, ha='center', va='bottom', fontproperties=thai_font, fontsize=10, color=col)

fig4_path = os.path.join(output_dir, "fig_3_3_interaction_sequence.png")
plt.savefig(fig4_path, dpi=300, bbox_inches='tight')
plt.close()
print("Generated:", fig4_path)

# -------------------------------------------------------------
# 5. Figure 4.1: Benchmark Gate B & System Tests Chart
# -------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.2), dpi=300)

# Bar chart 1: 9 Scenarios Benchmark
scenarios = ['F1\nRAM', 'F2\nDHCP', 'F3\nDNS', 'T1\nRAM', 'T2\nDHCP', 'T3\nDNS', 'C1\nRAM', 'C2\nDHCP', 'C3\nDNS']
scores = [10, 10, 10, 10, 10, 10, 10, 10, 10]
colors = ['#3b82f6']*3 + ['#10b981']*3 + ['#8b5cf6']*3

bars = ax1.bar(scenarios, scores, color=colors, width=0.6, edgecolor='#1e293b', lw=1.2)
ax1.set_ylim(0, 12)
ax1.set_ylabel('คะแนนคุณภาพการประเมิน (เต็ม 10)', fontproperties=thai_bold, fontsize=12)
ax1.set_title('(ก) ผลการประเมิน 9 สถานการณ์มาตรฐาน (Gate B)', fontproperties=thai_bold, fontsize=13, pad=12)
ax1.axhline(8, color='#ef4444', linestyle='--', lw=1.5, label='เกณฑ์ยอมรับขั้นต่ำ (80%)')
ax1.legend(prop=thai_font)

for bar in bars:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2.0, yval + 0.3, f"{yval}/10\n(100%)", ha='center', va='bottom',
             fontproperties=thai_bold, fontsize=9)

# Bar chart 2: System Test Suite by Module
modules = ['Task 1\nBoot', 'Task 2\nPrompt', 'Task 3\nRouter', 'Task 4\nRuntime', 'Task 5\nDB/Audit', 'Task 6\nEval', 'Task 7\nWeb/20', 'Task 8\nExport']
test_counts = [10, 7, 11, 10, 5, 5, 10, 3]

bars2 = ax2.bar(modules, test_counts, color='#0ea5e9', width=0.6, edgecolor='#0369a1', lw=1.2)
ax2.set_ylim(0, 14)
ax2.set_ylabel('จำนวนข้อทดสอบที่ผ่าน (ข้อ)', fontproperties=thai_bold, fontsize=12)
ax2.set_title('(ข) ผลการทดสอบระดับระบบอัตโนมัติ (61 ข้อทดสอบ ผ่าน 100%)', fontproperties=thai_bold, fontsize=13, pad=12)

for bar in bars2:
    yval = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2.0, yval + 0.3, f"{yval} ข้อ\nPASS", ha='center', va='bottom',
             fontproperties=thai_bold, fontsize=9)

plt.tight_layout()
fig5_path = os.path.join(output_dir, "fig_4_1_benchmark_results.png")
plt.savefig(fig5_path, dpi=300, bbox_inches='tight')
plt.close()
print("Generated:", fig5_path)
