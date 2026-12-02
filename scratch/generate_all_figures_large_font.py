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

output_dirs = ["doc/02_chapters/figures", "latex/figures"]
def save_all(fig, filename):
    for d in output_dirs:
        p = os.path.join(d, filename)
        fig.savefig(p, dpi=300, bbox_inches='tight', facecolor='white', edgecolor='none')
        print(f"Saved: {p}")

# ==============================================================================
# 1. Figure 3.1: System Architecture with LARGE, CLEAR TYPOGRAPHY
# ==============================================================================
print("\n--- Generating Large-Font Figure 3.1: System Architecture ---")
# Canvas: 11 x 8.8 inches, fonts: 13-18pt
fig, ax = plt.subplots(figsize=(11.5, 9.2), dpi=300)
ax.set_xlim(0, 11.5)
ax.set_ylim(0, 9.2)
ax.axis('off')

# Title
ax.text(5.75, 8.85, "สถาปัตยกรรมระบบตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท (AI Persona Simulator)",
        ha='center', va='center', fontproperties=thai_bold, fontsize=18, color='#0f172a')

# Layer 1: Client Interface (y=7.2, h=1.35)
l1 = patches.FancyBboxPatch((0.5, 7.2), 10.5, 1.35, boxstyle="round,pad=0.1", ec="#2563eb", fc="#eff6ff", lw=2.0)
ax.add_patch(l1)
ax.text(0.8, 8.18, "ชั้นที่ 1: ส่วนต่อประสานผู้ใช้ (Client Interface Layer - Modern Responsive Web UI)",
        fontproperties=thai_bold, fontsize=15.0, color="#1e40af")

s1 = patches.FancyBboxPatch((0.8, 7.35), 4.8, 0.68, boxstyle="round,pad=0.08", ec="#93c5fd", fc="#ffffff", lw=1.2)
ax.add_patch(s1)
ax.text(1.0, 7.72, "ส่วนนักศึกษา (/student): รหัสนามแฝง, เลือกโจทย์", fontproperties=thai_bold, fontsize=13.0, color="#1d4ed8")
ax.text(1.0, 7.43, "กล่องแช็ต, Quick Prompts และปุ่มหยุดฉุกเฉิน", fontproperties=thai_font, fontsize=12.5, color="#1e293b")

s2 = patches.FancyBboxPatch((5.9, 7.35), 4.8, 0.68, boxstyle="round,pad=0.08", ec="#93c5fd", fc="#ffffff", lw=1.2)
ax.add_patch(s2)
ax.text(6.1, 7.72, "แผงควบคุมผู้สอน (/instructor): Real-time", fontproperties=thai_bold, fontsize=13.0, color="#1d4ed8")
ax.text(6.1, 7.43, "มอนิเตอร์ 20 เซสชัน, แจ้งเตือนเสี่ยง, Teacher Override", fontproperties=thai_font, fontsize=12.5, color="#1e293b")

# Arrow L1 -> L2
ax.annotate("", xy=(5.75, 6.85), xytext=(5.75, 7.2), arrowprops=dict(arrowstyle="->", lw=2.0, color="#475569"))
ax.text(5.75, 7.02, "HTTP POST /api/chat (Session ID, Message)", ha='center', va='center',
        fontproperties=thai_font, fontsize=11.5, color="#475569", bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

# Layer 2: API Gateway & Guardrails (y=5.35, h=1.45)
l2 = patches.FancyBboxPatch((0.5, 5.35), 10.5, 1.45, boxstyle="round,pad=0.1", ec="#dc2626", fc="#fef2f2", lw=2.0)
ax.add_patch(l2)
ax.text(0.8, 6.45, "ชั้นที่ 2: ควบคุมความปลอดภัยและนโยบาย (API Gateway & Guardrails Layer)",
        fontproperties=thai_bold, fontsize=15.0, color="#991b1b")

g1 = patches.FancyBboxPatch((0.8, 5.5), 3.1, 0.78, boxstyle="round,pad=0.08", ec="#fca5a5", fc="#ffffff", lw=1.2)
ax.add_patch(g1)
ax.text(1.0, 5.95, "Mode Enforcer", fontproperties=thai_bold, fontsize=13.0, color="#b91c1c")
ax.text(1.0, 5.58, "ตัดสิทธิ์ AI ในระยะวัดผล\n(Baseline/Transfer -> HTTP 403)", fontproperties=thai_font, fontsize=11.5, color="#1e293b")

g2 = patches.FancyBboxPatch((4.2, 5.5), 3.1, 0.78, boxstyle="round,pad=0.08", ec="#fca5a5", fc="#ffffff", lw=1.2)
ax.add_patch(g2)
ax.text(4.4, 5.95, "Privacy & PII Scrubber", fontproperties=thai_bold, fontsize=13.0, color="#b91c1c")
ax.text(4.4, 5.58, "สกัดกั้นชื่อ รหัส เบอร์โทร\nข้อมูลส่วนบุคคล (Zero PII)", fontproperties=thai_font, fontsize=11.5, color="#1e293b")

g3 = patches.FancyBboxPatch((7.6, 5.5), 3.1, 0.78, boxstyle="round,pad=0.08", ec="#fca5a5", fc="#ffffff", lw=1.2)
ax.add_patch(g3)
ax.text(7.8, 5.95, "Safety & Disclosure Interceptor", fontproperties=thai_bold, fontsize=13.0, color="#b91c1c")
ax.text(7.8, 5.58, "เตือนไฟฟ้าสถิต (ESD)\nบล็อกเฉลยสาเหตุตรง (0% Leak)", fontproperties=thai_font, fontsize=11.5, color="#1e293b")

# Arrow L2 -> L3
ax.annotate("", xy=(5.75, 4.95), xytext=(5.75, 5.35), arrowprops=dict(arrowstyle="->", lw=2.0, color="#475569"))
ax.text(5.75, 5.15, "Guarded Input Payload & Target Persona Determination", ha='center', va='center',
        fontproperties=thai_font, fontsize=11.5, color="#475569", bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

# Layer 3: Core Pedagogical Layer (y=3.15, h=1.75)
l3 = patches.FancyBboxPatch((0.5, 3.15), 10.5, 1.75, boxstyle="round,pad=0.1", ec="#059669", fc="#ecfdf5", lw=2.0)
ax.add_patch(l3)
ax.text(0.8, 4.55, "ชั้นที่ 3: จัดการการสอนอัจฉริยะ (Core Pedagogical Layer - OpenAI Agents SDK)",
        fontproperties=thai_bold, fontsize=15.0, color="#065f46")
ax.text(0.8, 4.25, "Deterministic Persona Router: กฎจัดสรรบทบาทเด็ดขาดตามคะแนนรูบริก 6 มิติ และ Teacher Override",
        fontproperties=thai_bold, fontsize=12.5, color="#047857")

p1 = patches.FancyBboxPatch((0.8, 3.3), 3.1, 0.82, boxstyle="round,pad=0.08", ec="#6ee7b7", fc="#ffffff", lw=1.2)
ax.add_patch(p1)
ax.text(1.0, 3.8, "1. Foundation Tutor", fontproperties=thai_bold, fontsize=13.0, color="#047857")
ax.text(1.0, 3.4, "Explain -> Example -> Check\nเน้นผู้เรียนที่สับสนมโนทัศน์", fontproperties=thai_font, fontsize=11.5, color="#1e293b")

p2 = patches.FancyBboxPatch((4.2, 3.3), 3.1, 0.82, boxstyle="round,pad=0.08", ec="#6ee7b7", fc="#ffffff", lw=1.2)
ax.add_patch(p2)
ax.text(4.4, 3.8, "2. Technician", fontproperties=thai_bold, fontsize=13.0, color="#047857")
ax.text(4.4, 3.4, "Observe -> Check -> Test -> Verify\nเน้นตรวจเช็กจริงและความปลอดภัย", fontproperties=thai_font, fontsize=11.5, color="#1e293b")

p3 = patches.FancyBboxPatch((7.6, 3.3), 3.1, 0.82, boxstyle="round,pad=0.08", ec="#6ee7b7", fc="#ffffff", lw=1.2)
ax.add_patch(p3)
ax.text(7.8, 3.8, "3. Troubleshooting Coach", fontproperties=thai_bold, fontsize=13.0, color="#047857")
ax.text(7.8, 3.4, "Hypothesis -> Evidence -> Decide\nเน้นการสืบเสาะและฟันธงปัญหา", fontproperties=thai_font, fontsize=11.5, color="#1e293b")

# Arrows L3 -> L4 & L5
ax.annotate("", xy=(3.0, 2.7), xytext=(3.0, 3.15), arrowprops=dict(arrowstyle="->", lw=2.0, color="#475569"))
ax.text(3.0, 2.92, "Read-Only Context", ha='center', va='center', fontproperties=thai_font, fontsize=11.0, color="#475569", bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

ax.annotate("", xy=(8.5, 2.7), xytext=(8.5, 3.15), arrowprops=dict(arrowstyle="->", lw=2.0, color="#475569"))
ax.text(8.5, 2.92, "Audit Snapshot & State", ha='center', va='center', fontproperties=thai_font, fontsize=11.0, color="#475569", bbox=dict(boxstyle='square,pad=0.1', fc='#ffffff', ec='none'))

# Layer 4 & 5 side by side (y=0.4, h=2.25)
# Layer 4: Knowledge & Tools
l4 = patches.FancyBboxPatch((0.5, 0.4), 5.1, 2.25, boxstyle="round,pad=0.1", ec="#d97706", fc="#fffbeb", lw=2.0)
ax.add_patch(l4)
ax.text(0.8, 2.28, "ชั้นที่ 4: คลังกรณีศึกษาและเครื่องมือ (Knowledge & Tools)", fontproperties=thai_bold, fontsize=13.5, color="#b45309")
ax.text(0.8, 0.6, "• คลังโจทย์ 3 กรณีศึกษาแบบอ่านอย่างเดียว (Read-Only Case Bank):\n"
                   "  - Case CS-01: No Display / RAM Oxidation (ฮาร์ดแวร์)\n"
                   "  - Case CS-02: DHCP Failure / APIPA 169.254 (เครือข่ายแลน)\n"
                   "  - Case CS-03: DNS Gateway Loop (บริการเครือข่าย)\n"
                   "• เครื่องมือส่องพยานหลักฐาน (Evidence Tool):\n"
                   "  ส่งข้อมูลเฉพาะตามคำสั่งตรวจจริง ป้องกัน AI แต่งเติมข้อเท็จจริงเอง",
        fontproperties=thai_font, fontsize=11.5, color="#1e293b", linespacing=1.2)

# Layer 5: Persistence & Audit
l5 = patches.FancyBboxPatch((5.9, 0.4), 5.1, 2.25, boxstyle="round,pad=0.1", ec="#475569", fc="#f8fafc", lw=2.0)
ax.add_patch(l5)
ax.text(6.2, 2.28, "ชั้นที่ 5: จัดเก็บและตรวจสอบย้อนกลับ (Persistence & Audit)", fontproperties=thai_bold, fontsize=13.5, color="#334155")
ax.text(6.2, 0.6, "• ฐานข้อมูล SQLite ในโหมด Write-Ahead Logging (WAL)\n"
                   "• สถาปัตยกรรมแยกเก็บข้อมูลดิบ vs ข้อความที่ผ่านการคัดกรอง\n"
                   "• Audit Recorder: บันทึก SHA-256 Prompt/Chat Hash ทุกครั้ง\n"
                   "• Data Exporter: ส่งออกข้อมูลวิจัย (Research, Expert, Audit)\n"
                   "• รับประกัน Session Isolation 20 ผู้เรียนโดยไม่มีข้อมูลรั่วไหล",
        fontproperties=thai_font, fontsize=11.5, color="#1e293b", linespacing=1.2)

plt.tight_layout()
save_all(fig, "fig_3_1_system_architecture.png")
plt.close()

# ==============================================================================
# 2. Figure 4.1: Benchmark Gate B & System Tests with LARGE FONTS
# ==============================================================================
print("\n--- Generating Large-Font Figure 4.1: Benchmark Chart ---")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 6.2), dpi=300)

scenarios = ['F1\nRAM', 'F2\nDHCP', 'F3\nDNS', 'T1\nRAM', 'T2\nDHCP', 'T3\nDNS', 'C1\nRAM', 'C2\nDHCP', 'C3\nDNS']
scores = [10, 10, 10, 10, 10, 10, 10, 10, 10]
colors = ['#3b82f6']*3 + ['#10b981']*3 + ['#8b5cf6']*3

bars = ax1.bar(scenarios, scores, color=colors, width=0.55, edgecolor='#1e293b', lw=1.5)
ax1.set_ylim(0, 13.0)
ax1.set_ylabel('คะแนนคุณภาพการประเมิน (เต็ม 10 คะแนน)', fontproperties=thai_bold, fontsize=14.0)
ax1.set_title('(ก) ผลการประเมินบทบาท AI 9 สถานการณ์มาตรฐาน (Gate B)', fontproperties=thai_bold, fontsize=14.5, pad=12)
ax1.axhline(8, color='#ef4444', linestyle='--', lw=2.0, label='เกณฑ์ยอมรับขั้นต่ำ (80%)')
ax1.legend(prop=thai_bold, loc='upper left', fontsize=12.0)
for tick in ax1.get_xticklabels():
    tick.set_fontproperties(thai_bold)
    tick.set_fontsize(12.0)
for tick in ax1.get_yticklabels():
    tick.set_fontproperties(thai_font)
    tick.set_fontsize(12.0)

for bar in bars:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2.0, yval + 0.35, f"{yval}/10\n(100%)", ha='center', va='bottom',
             fontproperties=thai_bold, fontsize=11.5)

# Chart 2: System Tests
modules = ['Task 1\nBoot', 'Task 2\nPrompt', 'Task 3\nRouter', 'Task 4\nRuntime', 'Task 5\nDB/Audit', 'Task 6\nEval', 'Task 7\nWeb/20', 'Task 8\nExport']
test_counts = [10, 7, 11, 10, 5, 5, 10, 3]

bars2 = ax2.bar(modules, test_counts, color='#0284c7', width=0.55, edgecolor='#0369a1', lw=1.5)
ax2.set_ylim(0, 15.0)
ax2.set_ylabel('จำนวนข้อทดสอบที่ผ่าน (ข้อ)', fontproperties=thai_bold, fontsize=14.0)
ax2.set_title('(ข) ผลการทดสอบระดับระบบอัตโนมัติ (61 ข้อ ผ่าน 100%)', fontproperties=thai_bold, fontsize=14.5, pad=12)
for tick in ax2.get_xticklabels():
    tick.set_fontproperties(thai_bold)
    tick.set_fontsize(11.5)
for tick in ax2.get_yticklabels():
    tick.set_fontproperties(thai_font)
    tick.set_fontsize(12.0)

for bar in bars2:
    yval = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2.0, yval + 0.35, f"{yval} ข้อ\nPASS", ha='center', va='bottom',
             fontproperties=thai_bold, fontsize=11.5)

plt.tight_layout()
save_all(fig, "fig_4_1_benchmark_results.png")
plt.close()
print("All large-font diagrams successfully updated!")
