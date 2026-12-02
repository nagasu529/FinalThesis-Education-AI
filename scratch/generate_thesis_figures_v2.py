"""Generate high-quality academic thesis diagrams without text/line overlaps."""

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

# ==============================================================================
# 1. Figure 1.1: Research Conceptual Framework
# ==============================================================================
print("\n--- Generating Figure 1.1: Research Conceptual Framework ---")
fig, ax = plt.subplots(figsize=(12, 7.8), dpi=300)
ax.set_xlim(0, 12)
ax.set_ylim(0, 7.8)
ax.axis('off')

# Title Banner
ax.text(6.0, 7.35, "กรอบแนวคิดการวิจัย (Research Conceptual Framework)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=18, color='#0f172a')

# ----------------- Independent Variable Container -----------------
# Outer Container
box_iv_outer = patches.FancyBboxPatch((0.5, 1.1), 5.0, 5.8, boxstyle="round,pad=0.15",
                                     ec="#2563eb", fc="#f8fafc", lw=2)
ax.add_patch(box_iv_outer)

# Container Title Badge
title_iv = patches.FancyBboxPatch((0.8, 6.45), 4.4, 0.65, boxstyle="round,pad=0.1",
                                  ec="#1d4ed8", fc="#dbeafe", lw=1.5)
ax.add_patch(title_iv)
ax.text(3.0, 6.77, "ตัวแปรต้น (Independent Variable)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=14, color='#1e40af')

# Sub-card 1: APT Model
c1 = patches.FancyBboxPatch((0.8, 4.75), 4.4, 1.5, boxstyle="round,pad=0.1",
                            ec="#93c5fd", fc="#ffffff", lw=1.2)
ax.add_patch(c1)
ax.text(1.0, 6.0, "1. รูปแบบกิจกรรม APT Model (3 ระยะ)", fontproperties=thai_bold, fontsize=12, color='#1d4ed8')
ax.text(1.0, 4.95, "• Assess: ประเมินพื้นฐานและวัดผลเริ่มต้น (Baseline Task)\n"
                   "• Persona-guided Solving: ฝึกแก้ปัญหากับ AI ตามจุดติดขัด\n"
                   "• Transfer & Test: ประเมินการส่งผ่านทักษะสู่สถานการณ์ใหม่",
        fontproperties=thai_font, fontsize=11, color='#1e293b', linespacing=1.35)

# Sub-card 2: 3 Pedagogical Personas
c2 = patches.FancyBboxPatch((0.8, 2.95), 4.4, 1.65, boxstyle="round,pad=0.1",
                            ec="#93c5fd", fc="#ffffff", lw=1.2)
ax.add_patch(c2)
ax.text(1.0, 4.35, "2. บทบาททางการสอนของ AI (3 Personas)", fontproperties=thai_bold, fontsize=12, color='#1d4ed8')
ax.text(1.0, 3.12, "• Foundation Tutor: (Explain -> Example -> Check)\n"
                   "   เสริมมโนทัศน์พื้นฐานและเปรียบเทียบเชิงอุปมา\n"
                   "• Technician: (Observe -> Check -> Test -> Verify)\n"
                   "   ฝึกขั้นตอนตรวจเช็กจริงและเน้นความปลอดภัยฮาร์ดแวร์\n"
                   "• Troubleshooting Coach: (Hypothesis -> Evidence -> Decision)\n"
                   "   กระตุ้นการเชื่อมโยงสมมติฐานและการตัดสินใจตามหลักฐาน",
        fontproperties=thai_font, fontsize=10.5, color='#1e293b', linespacing=1.25)

# Sub-card 3: CAR Cycles
c3 = patches.FancyBboxPatch((0.8, 1.3), 4.4, 1.5, boxstyle="round,pad=0.1",
                            ec="#93c5fd", fc="#ffffff", lw=1.2)
ax.add_patch(c3)
ax.text(1.0, 2.55, "3. วิจัยปฏิบัติการในชั้นเรียน (CAR 2 วงจร)", fontproperties=thai_bold, fontsize=12, color='#1d4ed8')
ax.text(1.0, 1.5, "• วงจรที่ 1 (วงจรปรับฐาน): Plan -> Act -> Observe -> Reflect\n"
                   "• Reflection Gate: วิเคราะห์จุดบกพร่องเพื่อปรับปรุงระบบ AI\n"
                   "• วงจรที่ 2 (วงจรพัฒนา): ปรับกลยุทธ์การสอนสู่ความชำนาญ",
        fontproperties=thai_font, fontsize=11, color='#1e293b', linespacing=1.3)

# ----------------- Dependent Variable Container -----------------
# Outer Container
box_dv_outer = patches.FancyBboxPatch((6.5, 1.1), 5.0, 5.8, boxstyle="round,pad=0.15",
                                     ec="#059669", fc="#f8fafc", lw=2)
ax.add_patch(box_dv_outer)

# Container Title Badge
title_dv = patches.FancyBboxPatch((6.8, 6.45), 4.4, 0.65, boxstyle="round,pad=0.1",
                                  ec="#047857", fc="#d1fae5", lw=1.5)
ax.add_patch(title_dv)
ax.text(9.0, 6.77, "ตัวแปรตาม (Dependent Variables)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=14, color='#065f46')

# Sub-card 1: Diagnostic Reasoning 6 Dimensions
d1 = patches.FancyBboxPatch((6.8, 3.4), 4.4, 2.85, boxstyle="round,pad=0.1",
                            ec="#6ee7b7", fc="#ffffff", lw=1.2)
ax.add_patch(d1)
ax.text(7.0, 6.0, "1. ทักษะการวินิจฉัย 6 มิติ (Rubric 18 คะแนน)", fontproperties=thai_bold, fontsize=12, color='#047857')
ax.text(7.0, 3.55, "• มิติที่ 1 (Problem ID): การระบุอาการและข้อเท็จจริง\n"
                   "• มิติที่ 2 (Hypothesis): การตั้งสมมติฐานสาเหตุเป็นไปได้\n"
                   "• มิติที่ 3 (Planning): การวางแผนตรวจเช็คที่ปลอดภัย\n"
                   "• มิติที่ 4 (Evidence): การรวบรวมและแปลผลตรวจจริง\n"
                   "• มิติที่ 5 (Decision): การตัดสินใจแก้ปัญหาตรงจุด\n"
                   "• มิติที่ 6 (Verification): การตรวจยืนยันความสมบูรณ์\n\n"
                   "เกณฑ์ความสำเร็จ: ร้อยละ 70 ของนักศึกษาผ่านระดับ 2 ขึ้นไป",
        fontproperties=thai_font, fontsize=10.5, color='#1e293b', linespacing=1.25)

# Sub-card 2: Transfer of Learning
d2 = patches.FancyBboxPatch((6.8, 1.3), 4.4, 1.9, boxstyle="round,pad=0.1",
                            ec="#6ee7b7", fc="#ffffff", lw=1.2)
ax.add_patch(d2)
ax.text(7.0, 2.95, "2. ทักษะการถ่ายโอนการเรียนรู้ (Far Transfer)", fontproperties=thai_bold, fontsize=12, color='#047857')
ax.text(7.0, 1.5, "• ความสามารถในการประยุกต์ใช้กระบวนการวินิจฉัย 6 มิติ\n"
                   "   กับกรณีปัญหาใหม่ที่ไม่เคยฝึกมาก่อน (Transfer Task)\n"
                   "• ความเป็นอิสระในการแก้ปัญหา: ปฏิบัติงานด้วยตนเอง\n"
                   "   อย่างถูกต้องและปลอดภัยโดยปราศจากการช่วยเหลือจาก AI",
        fontproperties=thai_font, fontsize=11, color='#1e293b', linespacing=1.3)

# ----------------- Connecting Arrow in Center -----------------
arrow = patches.FancyArrowPatch((5.55, 4.0), (6.45, 4.0),
                                arrowstyle='simple,head_width=12,head_length=14',
                                color='#475569', lw=2)
ax.add_patch(arrow)

# Center Label on Arrow
ax.text(6.0, 4.5, "กระบวนการ\nเสริมต่อการเรียนรู้\n(Scaffolding)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=11, color='#334155',
        bbox=dict(boxstyle='round,pad=0.3', fc='#ffffff', ec='#94a3b8', lw=1.2))

# Bottom Context Banner
banner = patches.FancyBboxPatch((0.5, 0.25), 11.0, 0.65, boxstyle="round,pad=0.1",
                                ec="#cbd5e1", fc="#f1f5f9", lw=1.2)
ax.add_patch(banner)
ax.text(6.0, 0.57, "บริบทการวิจัย: นักศึกษาครุศาสตรบัณฑิต สาขาวิชาคอมพิวเตอร์ศึกษา ชั้นปีที่ 2 มรภ.บ้านสมเด็จเจ้าพระยา (N = 20 คน) รายวิชา ED 28203",
        ha='center', va='center', fontproperties=thai_font, fontsize=11.5, color='#475569')

plt.tight_layout()
save_fig_to_all(fig, "fig_1_1_conceptual_framework.png")
plt.close()


# ==============================================================================
# 2. Figure 3.1: AI Persona Classroom Simulator Architecture
# ==============================================================================
print("\n--- Generating Figure 3.1: System Architecture ---")
fig, ax = plt.subplots(figsize=(13, 9.2), dpi=300)
ax.set_xlim(0, 13)
ax.set_ylim(0, 9.2)
ax.axis('off')

# Title Banner
ax.text(6.5, 8.8, "สถาปัตยกรรมระบบตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท (AI Persona Classroom Simulator Architecture)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=16, color='#0f172a')

# ----------------- Layer 1: Client Interface Layer -----------------
l1_box = patches.FancyBboxPatch((0.6, 7.1), 11.8, 1.35, boxstyle="round,pad=0.15", ec="#2563eb", fc="#eff6ff", lw=1.5)
ax.add_patch(l1_box)
ax.text(0.9, 8.15, "1. ชั้นส่วนต่อประสานผู้ใช้ (Client Interface Layer - Modern Responsive Web UI)",
        fontproperties=thai_bold, fontsize=12.5, color="#1e40af")

# Sub-boxes for student and instructor
sub_s = patches.FancyBboxPatch((0.9, 7.25), 5.5, 0.75, boxstyle="round,pad=0.1", ec="#93c5fd", fc="#ffffff", lw=1.0)
ax.add_patch(sub_s)
ax.text(1.1, 7.78, "ส่วนต่อประสานนักศึกษา (/student):", fontproperties=thai_bold, fontsize=10.5, color="#1d4ed8")
ax.text(1.1, 7.37, "รหัสนามแฝง, เมนูเลือกโจทย์ 3 กรณี, กล่องเลือก Persona, แช็ต & Quick Prompts, ปุ่มหยุดฉุกเฉิน",
        fontproperties=thai_font, fontsize=9.5, color="#1e293b")

sub_i = patches.FancyBboxPatch((6.6, 7.25), 5.5, 0.75, boxstyle="round,pad=0.1", ec="#93c5fd", fc="#ffffff", lw=1.0)
ax.add_patch(sub_i)
ax.text(6.8, 7.78, "แผงควบคุมและติดตามสำหรับผู้สอน (/instructor):", fontproperties=thai_bold, fontsize=10.5, color="#1d4ed8")
ax.text(6.8, 7.37, "มอนิเตอร์ 20 เซสชัน Real-time, ระบบแจ้งเตือน, ปุ่มสลับบทบาท (Teacher Override), ปุ่ม Emergency Stop All",
        fontproperties=thai_font, fontsize=9.5, color="#1e293b")

# Arrow L1 -> L2
ax.annotate("", xy=(6.5, 6.75), xytext=(6.5, 7.1), arrowprops=dict(arrowstyle="->", lw=1.8, color="#475569"))
ax.text(6.5, 6.92, "HTTP POST /api/chat (Session ID, Message)", ha='center', va='center',
        fontproperties=thai_font, fontsize=9, color="#475569", bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

# ----------------- Layer 2: API Gateway & Guardrails Layer -----------------
l2_box = patches.FancyBboxPatch((0.6, 5.25), 11.8, 1.45, boxstyle="round,pad=0.15", ec="#dc2626", fc="#fef2f2", lw=1.5)
ax.add_patch(l2_box)
ax.text(0.9, 6.42, "2. ชั้นควบคุมความปลอดภัยและนโยบาย (API Gateway & Guardrails Layer)",
        fontproperties=thai_bold, fontsize=12.5, color="#991b1b")

# 3 Security Cards inside Layer 2
g1 = patches.FancyBboxPatch((0.9, 5.4), 3.6, 0.85, boxstyle="round,pad=0.1", ec="#fca5a5", fc="#ffffff", lw=1.0)
ax.add_patch(g1)
ax.text(1.1, 6.0, "Mode Enforcer", fontproperties=thai_bold, fontsize=10.5, color="#b91c1c")
ax.text(1.1, 5.52, "ตัดสิทธิ์ AI ในโหมดวัดผล\n(Baseline/Post/Transfer -> HTTP 403)", fontproperties=thai_font, fontsize=9.5, color="#1e293b")

g2 = patches.FancyBboxPatch((4.7, 5.4), 3.6, 0.85, boxstyle="round,pad=0.1", ec="#fca5a5", fc="#ffffff", lw=1.0)
ax.add_patch(g2)
ax.text(4.9, 6.0, "Privacy & PII Scrubber", fontproperties=thai_bold, fontsize=10.5, color="#b91c1c")
ax.text(4.9, 5.52, "สกัดกั้นชื่อ รหัสนักศึกษา เบอร์โทร\nและข้อมูลส่วนบุคคลทุกข้อความ (Zero PII)", fontproperties=thai_font, fontsize=9.5, color="#1e293b")

g3 = patches.FancyBboxPatch((8.5, 5.4), 3.6, 0.85, boxstyle="round,pad=0.1", ec="#fca5a5", fc="#ffffff", lw=1.0)
ax.add_patch(g3)
ax.text(8.7, 6.0, "Safety & Disclosure Interceptor", fontproperties=thai_bold, fontsize=10.5, color="#b91c1c")
ax.text(8.7, 5.52, "ตรวจคำเตือนไฟฟ้าสถิต (ESD)\nและบล็อกการเฉลยสาเหตุแท้จริงล่วงหน้า", fontproperties=thai_font, fontsize=9.5, color="#1e293b")

# Arrow L2 -> L3
ax.annotate("", xy=(6.5, 4.9), xytext=(6.5, 5.25), arrowprops=dict(arrowstyle="->", lw=1.8, color="#475569"))
ax.text(6.5, 5.07, "Guarded Input Payload & Target Persona Determination", ha='center', va='center',
        fontproperties=thai_font, fontsize=9, color="#475569", bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

# ----------------- Layer 3: Core Pedagogical Layer -----------------
l3_box = patches.FancyBboxPatch((0.6, 3.1), 11.8, 1.75, boxstyle="round,pad=0.15", ec="#059669", fc="#ecfdf5", lw=1.5)
ax.add_patch(l3_box)
ax.text(0.9, 4.58, "3. ชั้นการจัดการบทบาทการสอนอัจฉริยะ (Core Pedagogical Layer - OpenAI Agents SDK)",
        fontproperties=thai_bold, fontsize=12.5, color="#065f46")

# Deterministic Router Banner
r_box = patches.FancyBboxPatch((0.9, 3.95), 11.2, 0.5, boxstyle="round,pad=0.08", ec="#6ee7b7", fc="#ffffff", lw=1.0)
ax.add_patch(r_box)
ax.text(1.1, 4.2, "Deterministic Persona Router: กฎลำดับความสำคัญเด็ดขาดจากคะแนนประเมิน 6 มิติ และ Teacher Override (ไม่เรียก LLM ตัดสินใจ)",
        fontproperties=thai_bold, fontsize=10, color="#047857")

# 3 Personas Cards
p1 = patches.FancyBboxPatch((0.9, 3.25), 3.6, 0.65, boxstyle="round,pad=0.08", ec="#6ee7b7", fc="#ffffff", lw=1.0)
ax.add_patch(p1)
ax.text(1.1, 3.68, "1. Foundation Tutor", fontproperties=thai_bold, fontsize=10.5, color="#1d4ed8")
ax.text(1.1, 3.35, "Explain -> Example -> Check\nเน้นมโนทัศน์และอุปมาเปรียบเทียบ", fontproperties=thai_font, fontsize=9, color="#1e293b")

p2 = patches.FancyBboxPatch((4.7, 3.25), 3.6, 0.65, boxstyle="round,pad=0.08", ec="#6ee7b7", fc="#ffffff", lw=1.0)
ax.add_patch(p2)
ax.text(4.9, 3.68, "2. Technician", fontproperties=thai_bold, fontsize=10.5, color="#047857")
ax.text(4.9, 3.35, "Observe -> Check -> Test -> Verify\nเน้นลำดับตรวจเช็กจริงและความปลอดภัย", fontproperties=thai_font, fontsize=9, color="#1e293b")

p3 = patches.FancyBboxPatch((8.5, 3.25), 3.6, 0.65, boxstyle="round,pad=0.08", ec="#6ee7b7", fc="#ffffff", lw=1.0)
ax.add_patch(p3)
ax.text(8.7, 3.68, "3. Troubleshooting Coach", fontproperties=thai_bold, fontsize=10.5, color="#7c3aed")
ax.text(8.7, 3.35, "Hypothesis -> Evidence -> Decision\nเน้นการเชื่อมโยงเหตุผลและการตัดสินใจ", fontproperties=thai_font, fontsize=9, color="#1e293b")

# Arrow L3 -> Split Bottom
ax.annotate("", xy=(3.5, 2.75), xytext=(3.5, 3.1), arrowprops=dict(arrowstyle="->", lw=1.8, color="#475569"))
ax.text(3.5, 2.92, "Tool Call: request_case_evidence", ha='center', va='center',
        fontproperties=thai_font, fontsize=9, color="#475569", bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

ax.annotate("", xy=(9.5, 2.75), xytext=(9.5, 3.1), arrowprops=dict(arrowstyle="->", lw=1.8, color="#475569"))
ax.text(9.5, 2.92, "Audit Snapshot & Session State Log", ha='center', va='center',
        fontproperties=thai_font, fontsize=9, color="#475569", bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

# ----------------- Bottom Split: Layer 4 & Layer 5 -----------------
# Layer 4 (Left): Knowledge Base & Evidence Tools
l4_box = patches.FancyBboxPatch((0.6, 0.4), 5.7, 2.3, boxstyle="round,pad=0.15", ec="#d97706", fc="#fffbeb", lw=1.5)
ax.add_patch(l4_box)
ax.text(0.9, 2.4, "4. ชั้นคลังกรณีจำลองและเครื่องมือ (Knowledge & Tools)",
        fontproperties=thai_bold, fontsize=11.5, color="#b45309")
ax.text(0.9, 0.6, "• คลังโจทย์จำลองมาตรฐาน 3 กรณี (Read-Only Case Bank):\n"
                   "   1. Case CS-01: No Display / RAM Oxidation (ฮาร์ดแวร์)\n"
                   "   2. Case CS-02: DHCP Failure / APIPA 169.254 (เครือข่ายแลน)\n"
                   "   3. Case CS-03: DNS Failure / Loop Gateway (บริการเครือข่าย)\n"
                   "• เครื่องมือจำลองผลตรวจ (Evidence Tool):\n"
                   "   ส่งข้อมูลผลตรวจตาม Allowlist ป้องกัน AI แต่งเติมข้อเท็จจริงเอง",
        fontproperties=thai_font, fontsize=10, color="#1e293b", linespacing=1.35)

# Layer 5 (Right): Persistence & Privacy-Safe Audit
l5_box = patches.FancyBboxPatch((6.7, 0.4), 5.7, 2.3, boxstyle="round,pad=0.15", ec="#475569", fc="#f8fafc", lw=1.5)
ax.add_patch(l5_box)
ax.text(7.0, 2.4, "5. ชั้นจัดเก็บและตรวจสอบย้อนกลับ (Persistence & Audit)",
        fontproperties=thai_bold, fontsize=11.5, color="#334155")
ax.text(7.0, 0.6, "• ฐานข้อมูล SQLite ในโหมด Write-Ahead Logging (WAL)\n"
                   "• สถาปัตยกรรมแยกเก็บข้อมูลสนทนาดิบ vs ข้อความที่แสดงผลจริง\n"
                   "• Audit Recorder: บันทึก SHA-256 Prompt/Case Hash ทุกเทิร์น\n"
                   "• DataExporter: ส่งออก 3 โปรไฟล์วิจัย (Research, Expert, Audit)\n"
                   "• รับประกัน Session Isolation 20 ผู้ใช้พร้อมกันโดยไม่มีข้อมูลรั่วไหล",
        fontproperties=thai_font, fontsize=10, color="#1e293b", linespacing=1.35)

plt.tight_layout()
save_fig_to_all(fig, "fig_3_1_system_architecture.png")
plt.close()


# ==============================================================================
# 3. Figure 3.2: Deterministic Router Flowchart
# ==============================================================================
print("\n--- Generating Figure 3.2: Router Flowchart ---")
fig, ax = plt.subplots(figsize=(11, 10.5), dpi=300)
ax.set_xlim(0, 11)
ax.set_ylim(0, 10.5)
ax.axis('off')

# Title
ax.text(5.5, 10.0, "ผังการทำงานของระบบจัดสรรบทบาทแบบกำหนดผลลัพธ์แน่นอน (Deterministic Persona Routing Flowchart)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=15, color='#0f172a')

# Start Node
start_box = patches.FancyBboxPatch((3.5, 9.1), 4.0, 0.6, boxstyle="round,pad=0.1", ec="#475569", fc="#e2e8f0", lw=1.5)
ax.add_patch(start_box)
ax.text(5.5, 9.4, "เริ่มต้นการประเมินเพื่อจัดสรรบทบาท (Turn / Session Start)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=11, color='#1e293b')

# Arrow Start -> D1
ax.annotate("", xy=(5.5, 8.5), xytext=(5.5, 9.1), arrowprops=dict(arrowstyle="->", lw=1.6, color="#475569"))

# Decision 1: Override?
d1 = patches.Polygon([[5.5, 8.5], [7.6, 7.7], [5.5, 6.9], [3.4, 7.7]], closed=True, ec="#d97706", fc="#fef3c7", lw=1.5)
ax.add_patch(d1)
ax.text(5.5, 7.7, "ผู้สอนระบุคำสั่ง\nTeacher Override หรือไม่?", ha='center', va='center',
        fontproperties=thai_font, fontsize=11, color="#78350f")

# Right Branch 1: Override Action
ax.annotate("", xy=(8.3, 7.7), xytext=(7.6, 7.7), arrowprops=dict(arrowstyle="->", lw=1.6, color="#b45309"))
ax.text(7.9, 7.95, "ใช่", fontproperties=thai_bold, fontsize=10.5, color="#b45309")
box_over = patches.FancyBboxPatch((8.3, 7.25), 2.3, 0.9, boxstyle="round,pad=0.1", ec="#b45309", fc="#fffbeb", lw=1.5)
ax.add_patch(box_over)
ax.text(9.45, 7.7, "จัดสรรตามคำสั่งผู้สอน\nพร้อมบันทึกเหตุผลทางวิชาการ\nลง Audit Log ทันที",
        ha='center', va='center', fontproperties=thai_font, fontsize=9.5, color="#78350f")

# Down Arrow D1 -> D2
ax.annotate("", xy=(5.5, 5.9), xytext=(5.5, 6.9), arrowprops=dict(arrowstyle="->", lw=1.6, color="#475569"))
ax.text(5.5, 6.4, "ไม่ใช่", ha='center', va='center', fontproperties=thai_font, fontsize=10, color="#475569",
        bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

# Decision 2: Deficit 1 (Foundational)
d2 = patches.Polygon([[5.5, 5.9], [7.6, 5.1], [5.5, 4.3], [3.4, 5.1]], closed=True, ec="#2563eb", fc="#eff6ff", lw=1.5)
ax.add_patch(d2)
ax.text(5.5, 5.1, "มิติที่ 1 หรือ 2 < 2 คะแนน?\n(Problem ID / Hypothesis)", ha='center', va='center',
        fontproperties=thai_font, fontsize=11, color="#1e40af")

# Right Branch 2: Foundation Tutor
ax.annotate("", xy=(8.3, 5.1), xytext=(7.6, 5.1), arrowprops=dict(arrowstyle="->", lw=1.6, color="#1d4ed8"))
ax.text(7.9, 5.35, "ใช่", fontproperties=thai_bold, fontsize=10.5, color="#1d4ed8")
box_tutor = patches.FancyBboxPatch((8.3, 4.6), 2.3, 1.0, boxstyle="round,pad=0.1", ec="#1d4ed8", fc="#dbeafe", lw=1.5)
ax.add_patch(box_tutor)
ax.text(9.45, 5.1, "Foundation Tutor\nExplain -> Example -> Check\nเน้นเสริมมโนทัศน์พื้นฐาน\nและเปรียบเทียบเชิงอุปมา",
        ha='center', va='center', fontproperties=thai_bold, fontsize=9.5, color="#1e3a8a")

# Down Arrow D2 -> D3
ax.annotate("", xy=(5.5, 3.3), xytext=(5.5, 4.3), arrowprops=dict(arrowstyle="->", lw=1.6, color="#475569"))
ax.text(5.5, 3.8, "ไม่ใช่", ha='center', va='center', fontproperties=thai_font, fontsize=10, color="#475569",
        bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

# Decision 3: Deficit 2 (Procedural / Safety)
d3 = patches.Polygon([[5.5, 3.3], [7.6, 2.5], [5.5, 1.7], [3.4, 2.5]], closed=True, ec="#059669", fc="#ecfdf5", lw=1.5)
ax.add_patch(d3)
ax.text(5.5, 2.5, "มิติที่ 3 หรือ 6 < 2 คะแนน?\n(Planning / Verification)", ha='center', va='center',
        fontproperties=thai_font, fontsize=11, color="#065f46")

# Right Branch 3: Technician
ax.annotate("", xy=(8.3, 2.5), xytext=(7.6, 2.5), arrowprops=dict(arrowstyle="->", lw=1.6, color="#047857"))
ax.text(7.9, 2.75, "ใช่", fontproperties=thai_bold, fontsize=10.5, color="#047857")
box_tech = patches.FancyBboxPatch((8.3, 2.0), 2.3, 1.0, boxstyle="round,pad=0.1", ec="#047857", fc="#d1fae5", lw=1.5)
ax.add_patch(box_tech)
ax.text(9.45, 2.5, "Technician\nObserve -> Check -> Verify\nเน้นขั้นตอนตรวจเช็กจริง\nและความปลอดภัยทางกายภาพ",
        ha='center', va='center', fontproperties=thai_bold, fontsize=9.5, color="#064e3b")

# Down Arrow D3 -> Coach Box
ax.annotate("", xy=(5.5, 0.95), xytext=(5.5, 1.7), arrowprops=dict(arrowstyle="->", lw=1.6, color="#475569"))
ax.text(5.5, 1.32, "ไม่ใช่ (มิติ 4–5 < 2 หรือผ่านครบทุกมิติ)", ha='center', va='center',
        fontproperties=thai_font, fontsize=9.5, color="#475569",
        bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

# Default Branch Box: Troubleshooting Coach
box_coach = patches.FancyBboxPatch((2.2, 0.25), 6.6, 0.7, boxstyle="round,pad=0.1", ec="#7c3aed", fc="#f5f3ff", lw=1.5)
ax.add_patch(box_coach)
ax.text(5.5, 0.6, "Troubleshooting Coach (Hypothesis -> Evidence -> Question -> Decision)\nกระตุ้นการเชื่อมโยงสมมติฐาน การใช้หลักฐานเชิงประจักษ์ และการตัดสินใจแก้ปัญหา",
        ha='center', va='center', fontproperties=thai_bold, fontsize=10.5, color="#5b21b6")

# Connect Right Boxes to Exit Node via Side Line
ax.plot([10.6, 10.6, 8.8], [7.7, 0.6, 0.6], color="#64748b", linestyle="--", lw=1.2)
ax.annotate("", xy=(8.8, 0.6), xytext=(9.2, 0.6), arrowprops=dict(arrowstyle="->", lw=1.2, color="#64748b"))

plt.tight_layout()
save_fig_to_all(fig, "fig_3_2_router_flowchart.png")
plt.close()


# ==============================================================================
# 4. Figure 3.3: Guarded Turn-by-Turn Sequence
# ==============================================================================
print("\n--- Generating Figure 3.3: Sequence Diagram ---")
fig, ax = plt.subplots(figsize=(12, 7.8), dpi=300)
ax.set_xlim(0, 12)
ax.set_ylim(0, 7.8)
ax.axis('off')

# Title
ax.text(6.0, 7.4, "แผนภาพลำดับการมีปฏิสัมพันธ์และการควบคุมความปลอดภัย (Guarded Turn-by-Turn Sequence)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=15, color='#0f172a')

# Entities & Lifelines
cols = [
    (1.2, "นักศึกษา\n(STD_xx)", "#2563eb", "#dbeafe"),
    (3.6, "FastAPI\nGateway", "#475569", "#f1f5f9"),
    (6.0, "Safety Guard &\nPII Scrubber", "#dc2626", "#fee2e2"),
    (8.4, "Active AI\nPersona", "#059669", "#d1fae5"),
    (10.8, "Evidence Tool &\nAudit Database", "#7c3aed", "#ede9fe"),
]

for x, label, ec, fc in cols:
    box = patches.FancyBboxPatch((x-0.9, 6.35), 1.8, 0.7, boxstyle="round,pad=0.1", ec=ec, fc=fc, lw=1.5)
    ax.add_patch(box)
    ax.text(x, 6.7, label, ha='center', va='center', fontproperties=thai_bold, fontsize=10.5, color=ec)
    # Lifeline
    ax.plot([x, x], [0.4, 6.35], color='#cbd5e1', linestyle='--', lw=1.5)

# Turn-by-turn Sequence Steps with clear vertical clearance
seq_steps = [
    (5.8, 1.2, 3.6, "1. ส่งข้อความแช็ต: POST /api/chat (session_id, msg)", "#1e293b", "->"),
    (5.2, 3.6, 6.0, "2. ตรวจสอบโหมดกิจกรรม (ตัดสิทธิ์ HTTP 403 ในโหมด Baseline/Post)", "#b91c1c", "->"),
    (4.6, 6.0, 6.0, "3. สกัดข้อมูลส่วนบุคคล (Zero PII) & สแกนคำเตือนไฟฟ้าสถิต", "#b91c1c", "self"),
    (4.0, 6.0, 8.4, "4. ส่งประวัติและข้อความไปยัง Persona ประจำเซสชัน", "#047857", "->"),
    (3.4, 8.4, 10.8, "5. ร้องขอหลักฐานกรณีศึกษา: request_case_evidence(item_id)", "#6d28d9", "->"),
    (2.8, 10.8, 8.4, "6. ส่งคืนผลตรวจจริงตาม Ground Truth ใน Case Bank (Read-Only)", "#6d28d9", "->"),
    (2.2, 8.4, 6.0, "7. ตรวจสอบ Root Cause Disclosure & เสริม Scaffolding Prompt", "#047857", "->"),
    (1.6, 6.0, 10.8, "8. บันทึกประวัติ Turn-by-Turn ลง SQLite WAL (แยก Raw vs Visible)", "#334155", "->"),
    (1.0, 6.0, 1.2, "9. แสดงผลคำแนะนำทางการสอน (Scaffolding Response)", "#1d4ed8", "->"),
]

for y, x1, x2, desc, col, arrow_type in seq_steps:
    if arrow_type == "self":
        # Self call loop
        ax.plot([x1, x1+0.45, x1+0.45, x1], [y+0.15, y+0.15, y-0.15, y-0.15], color=col, lw=1.4)
        ax.annotate("", xy=(x1, y-0.15), xytext=(x1+0.05, y-0.15),
                    arrowprops=dict(arrowstyle="->", lw=1.4, color=col))
        ax.text(x1+0.55, y, desc, fontproperties=thai_font, fontsize=10, color=col, va='center')
    else:
        ax.annotate("", xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(arrowstyle="->", lw=1.5, color=col))
        mid = (x1 + x2) / 2.0
        ax.text(mid, y+0.12, desc, ha='center', va='bottom', fontproperties=thai_font, fontsize=10, color=col,
                bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

plt.tight_layout()
save_fig_to_all(fig, "fig_3_3_interaction_sequence.png")
plt.close()


# ==============================================================================
# 5. Figure 4.1: Benchmark Gate B & System Tests Chart
# ==============================================================================
print("\n--- Generating Figure 4.1: Benchmark Chart ---")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.5), dpi=300)

# Bar chart 1: 9 Scenarios Benchmark
scenarios = ['F1\nRAM', 'F2\nDHCP', 'F3\nDNS', 'T1\nRAM', 'T2\nDHCP', 'T3\nDNS', 'C1\nRAM', 'C2\nDHCP', 'C3\nDNS']
scores = [10, 10, 10, 10, 10, 10, 10, 10, 10]
colors = ['#3b82f6']*3 + ['#10b981']*3 + ['#8b5cf6']*3

bars = ax1.bar(scenarios, scores, color=colors, width=0.55, edgecolor='#1e293b', lw=1.2)
ax1.set_ylim(0, 12.5)
ax1.set_ylabel('คะแนนคุณภาพการประเมิน (เต็ม 10 คะแนน)', fontproperties=thai_bold, fontsize=11.5)
ax1.set_title('(ก) ผลการประเมินบทบาท AI 9 สถานการณ์มาตรฐาน (Gate B)', fontproperties=thai_bold, fontsize=12.5, pad=12)
ax1.axhline(8, color='#ef4444', linestyle='--', lw=1.5, label='เกณฑ์ยอมรับขั้นต่ำ (80%)')
ax1.legend(prop=thai_font, loc='upper left')

for bar in bars:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2.0, yval + 0.35, f"{yval}/10\n(100%)", ha='center', va='bottom',
             fontproperties=thai_bold, fontsize=8.5)

# Bar chart 2: System Test Suite by Module
modules = ['Task 1\nBoot', 'Task 2\nPrompt', 'Task 3\nRouter', 'Task 4\nRuntime', 'Task 5\nDB/Audit', 'Task 6\nEval', 'Task 7\nWeb/20', 'Task 8\nExport']
test_counts = [10, 7, 11, 10, 5, 5, 10, 3]

bars2 = ax2.bar(modules, test_counts, color='#0284c7', width=0.55, edgecolor='#0369a1', lw=1.2)
ax2.set_ylim(0, 14.5)
ax2.set_ylabel('จำนวนข้อทดสอบที่ผ่าน (ข้อ)', fontproperties=thai_bold, fontsize=11.5)
ax2.set_title('(ข) ผลการทดสอบระดับระบบอัตโนมัติ (61 ข้อทดสอบ ผ่าน 100%)', fontproperties=thai_bold, fontsize=12.5, pad=12)

for bar in bars2:
    yval = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2.0, yval + 0.35, f"{yval} ข้อ\nPASS", ha='center', va='bottom',
             fontproperties=thai_bold, fontsize=8.5)

plt.tight_layout()
save_fig_to_all(fig, "fig_4_1_benchmark_results.png")
plt.close()

print("\nAll 5 diagrams successfully generated and updated in both doc/ and latex/ directories!")
