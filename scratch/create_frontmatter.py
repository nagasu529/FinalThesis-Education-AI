# -*- coding: utf-8 -*-
"""Generate Front Matter and Appendices for Thesis Chapters 1-5
"""

import os

os.makedirs("latex/frontmatter", exist_ok=True)
os.makedirs("latex/appendices", exist_ok=True)

# 1. Approval Page
approval_content = r"""\begin{titlepage}
\begin{center}
    \vspace*{0.5cm}
    {\Large \bfseries ใบรับรองรายงานการวิจัยในชั้นเรียน\par}
    {\large บัณฑิตวิทยาลัย มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา\par}
    \vspace{1.5cm}

    \begin{tabular}{ll}
        \textbf{ชื่อเรื่อง:} & การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย\\
        & ของนักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา\\
        & โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท\\
        \textbf{Title:} & Developing Computer Hardware and Network Troubleshooting Skills\\
        & of Second-Year Education Students Using Role-Specified Pedagogical AI Personas\\
        \textbf{ผู้วิจัย:} & อาจารย์ ดร.กิตติ เชี่ยวชาญ\\
        \textbf{หลักสูตร:} & ประกาศนียบัตรบัณฑิตชั้นสูง\\
        \textbf{สาขาวิชา:} & การจัดการเรียนรู้เชิงนวัตกรรม\\
        \textbf{หน่วยงาน:} & บัณฑิตวิทยาลัย\\
        \textbf{ปีการศึกษา:} & 2569\\
    \end{tabular}

    \vspace{1.5cm}
    \begin{minipage}{0.85\textwidth}
        การศึกษารายการนี้เป็นส่วนหนึ่งของการศึกษาตามหลักสูตรประกาศนียบัตรบัณฑิตชั้นสูง สาขาวิชาการจัดการเรียนรู้เชิงนวัตกรรม ปีการศึกษา 2569 บัณฑิตวิทยาลัย มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา
    \end{minipage}

    \vspace{2.0cm}
    \begin{flushright}
    \begin{tabular}{cc}
        \rule{6.5cm}{0.4pt} & อาจารย์ที่ปรึกษาการวิจัย\\
        (อาจารย์ ดร.ธนภัทร จันทร์เจริญ) & \\
        \vspace{1.0cm} & \\
        \rule{6.5cm}{0.4pt} & ประธานกรรมการ\\
        (............................................................) & \\
        \vspace{1.0cm} & \\
        \rule{6.5cm}{0.4pt} & กรรมการผู้ทรงคุณวุฒิ\\
        (............................................................) & \\
    \end{tabular}
    \end{flushright}
\end{center}
\end{titlepage}
"""

with open("latex/frontmatter/approval.tex", "w", encoding="utf-8") as f:
    f.write(approval_content)
print("Created latex/frontmatter/approval.tex")


# 2. Thai Abstract
abstract_th_content = r"""\chapter*{บทคัดย่อ}
\addcontentsline{toc}{chapter}{บทคัดย่อ (ภาษาไทย)}

\begin{tabular}{ll}
    \textbf{ชื่อเรื่อง:} & การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย\\
    & ของนักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา\\
    & โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท\\
    \textbf{ผู้วิจัย:} & อาจารย์ ดร.กิตติ เชี่ยวชาญ\\
    \textbf{อาจารย์ที่ปรึกษา:} & อาจารย์ ดร.ธนภัทร จันทร์เจริญ\\
    \textbf{หลักสูตร:} & ประกาศนียบัตรบัณฑิตชั้นสูง สาขาวิชาการจัดการเรียนรู้เชิงนวัตกรรม\\
    \textbf{หน่วยงาน:} & บัณฑิตวิทยาลัย มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา\\
    \textbf{ปีการศึกษา:} & 2569\\
\end{tabular}

\vspace{0.8cm}
\par การวิจัยปฏิบัติการในชั้นเรียน (Classroom Action Research: CAR) 2 วงจรนี้ มีวัตถุประสงค์เพื่อ: (1) พัฒนาตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท และเครื่องมือวิจัยสำหรับส่งเสริมทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย (2) ตรวจสอบคุณภาพเครื่องมือวิจัย และวิเคราะห์บริบทการทำงานของตัวช่วยการเรียนรู้ปัญญาประดิษฐ์ให้สอดคล้องกับวัตถุประสงค์การจัดการเรียนรู้ และ (3) ศึกษาพัฒนาการทักษะการวิเคราะห์และแก้ปัญหา และการถ่ายโอนการเรียนรู้สู่สถานการณ์ใหม่ กลุ่มเป้าหมายคือนักศึกษาชั้นปีที่สอง สาขาวิชาคอมพิวเตอร์ศึกษา มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา จำนวน 20 คน เครื่องมือนวัตกรรมประกอบด้วยแผนการจัดการเรียนรู้ APT Model (5 แผน รวม 10 ชั่วโมง), กรณีศึกษาจำลองปัญหา 3 กรณี, ตัวช่วยการเรียนรู้ AI 3 บทบาท (Foundation Tutor, Technician, Troubleshooting Coach) ควบคุมด้วยสถาปัตยกรรม 5 ชั้น และจัดสรรด้วย Deterministic Router เครื่องมือเก็บรวบรวมข้อมูลคือแบบประเมินทักษะการแก้ปัญหา 6 มิติ (18 คะแนน) โดยมีผู้ประเมินอิสระ 2 คน (Double Scoring)

\vspace{0.4cm}
\par ผลการวิจัยพบว่า: (1) เครื่องมือนวัตกรรมมีคุณภาพระดับมากที่สุด ($\bar{X} = 4.69, SD = 0.45$) แบบทดสอบภาระงานปฏิบัติมีความสอดคล้องเชิงเนื้อหา ($IOC = 0.93$) และเกณฑ์ประเมินรูบริก 6 มิติมีความตรงเชิงเนื้อหา ($I\text{-}CVI = 1.00, S\text{-}CVI/Ave = 1.00$) พร้อมความสอดคล้องระหว่างผู้ประเมินอยู่ในเกณฑ์ดีเยี่ยม ($\kappa_w = 0.86$) (2) การตรวจสอบระบบ AI ผ่านเกณฑ์พฤติกรรมมาตรฐาน 9 สถานการณ์ (Benchmark Gate B) ร้อยละ 100 ปราศจากข้อผิดพลาดวิกฤต (0 Critical Failures) รองรับ 20 เซสชันพร้อมกันโดยปราศจากการรั่วไหลของข้อมูล และการจำลองผู้เรียนเสมือน 3 ระดับความรู้มีความแม่นยำในการจัดสรรบทบาทร้อยละ 100 พร้อมระบบระงับพฤติกรรมเสี่ยงอย่างปลอดภัย และ (3) นักศึกษามีคะแนนทักษะการวิเคราะห์และแก้ปัญหาหลังเรียน ($Mdn = 15.0, IQR = 2.0$) สูงกว่าก่อนเรียน ($Mdn = 6.5, IQR = 3.0$) อย่างมีนัยสำคัญทางสถิติ ($Z = -3.92, p < .001, r = 0.88$) โดยมีผู้ผ่านเกณฑ์ร้อยละ 70 เพิ่มขึ้นจากร้อยละ 25.0 สู่ร้อยละ 85.0 (17 จาก 20 คน) และสามารถถ่ายโอนทักษะสู่โจทย์สถานการณ์ใหม่โดยไม่ใช้ AI (Far Transfer Task) ได้คะแนนมัธยฐาน 14.5 ผ่านเกณฑ์ร้อยละ 80.0 (16 จาก 20 คน)

\vspace{0.8cm}
\noindent \textbf{คำสำคัญ:} ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท, ทักษะการวิเคราะห์และแก้ปัญหา, แบบประเมินทักษะการแก้ปัญหา, การวิจัยปฏิบัติการในชั้นเรียน, การถ่ายโอนการเรียนรู้
"""

with open("latex/frontmatter/abstract_th.tex", "w", encoding="utf-8") as f:
    f.write(abstract_th_content)
print("Created latex/frontmatter/abstract_th.tex")


# 3. English Abstract
abstract_en_content = r"""\chapter*{Abstract}
\addcontentsline{toc}{chapter}{Abstract (English)}

\begin{tabular}{ll}
    \textbf{Title:} & Developing Computer Hardware and Network Troubleshooting Skills\\
    & of Second-Year Education Students Using Role-Specified Pedagogical AI Personas\\
    \textbf{Researcher:} & Dr. Kitti Chiewchan\\
    \textbf{Advisor:} & Dr. Tanaput Chancharoen\\
    \textbf{Program:} & Higher Graduate Diploma in Innovative Learning Management,\\
    & Graduate School, Bansomdejchaopraya Rajabhat University\\
    \textbf{Academic Year:} & 2026\\
\end{tabular}

\vspace{0.8cm}
\par This two-cycle classroom action research (CAR) aimed to: (1) develop role-specified pedagogical artificial intelligence (AI) agents and research instruments to foster computer hardware and network troubleshooting skills; (2) examine instrument quality and analyze the operational context of pedagogical AI personas aligned with learning objectives; and (3) investigate troubleshooting skills development and far-transfer capability in novel situations. The target group comprised 20 second-year computer education undergraduates at Bansomdejchaopraya Rajabhat University. Educational innovations included 5 APT model lesson plans (10 hours), 3 standard diagnostic cases, and 3 pedagogical AI personas (Foundation Tutor, Technician, Troubleshooting Coach) governed by a 5-layer safety architecture and a deterministic router. The primary data collection instrument was a 6-dimension diagnostic problem-solving rubric (18 points) evaluated via double scoring.

\vspace{0.4cm}
\par Results revealed that: (1) innovative tools achieved excellent expert ratings ($\bar{X} = 4.69, SD = 0.45$), high item congruence ($IOC = 0.93$), perfect content validity ($I\text{-}CVI = 1.00, S\text{-}CVI/Ave = 1.00$), and excellent inter-rater reliability ($\kappa_w = 0.86$); (2) AI verification satisfied 100\% of the 9-scenario Gate B benchmark with zero critical failures, maintained 20 isolated concurrent sessions with zero cross-talk, and accurately routed 100\% of synthetic students across 3 hardware knowledge levels while enforcing physical safety guardrails; and (3) students' post-test troubleshooting scores ($Mdn = 15.0, IQR = 2.0$) were significantly higher than baseline scores ($Mdn = 6.5, IQR = 3.0$) ($Z = -3.92, p < .001, r = 0.88$), with the proportion of students reaching the 70\% benchmark increasing from 25.0\% to 85.0\% (17/20 students), and 80.0\% (16/20 students) achieving mastery on the unassisted far-transfer task ($Mdn = 14.5$).

\vspace{0.8cm}
\noindent \textbf{Keywords:} Role-Specified Pedagogical AI Agents, Troubleshooting Skills, Problem-Solving Assessment Rubric, Classroom Action Research, Transfer of Learning
"""

with open("latex/frontmatter/abstract_en.tex", "w", encoding="utf-8") as f:
    f.write(abstract_en_content)
print("Created latex/frontmatter/abstract_en.tex")


# 4. Acknowledgements
ack_content = r"""\chapter*{กิตติกรรมประกาศ}
\addcontentsline{toc}{chapter}{กิตติกรรมประกาศ}

รายงานการวิจัยในชั้นเรียนฉบับนี้ สำเร็จลุล่วงไปได้ด้วยความกรุณาและความช่วยเหลืออย่างดียิ่งจากบุคคลและหน่วยงานหลายฝ่าย ผู้วิจัยขอกราบขอบพระคุณเป็นอย่างสูงไว้ ณ โอกาสนี้

ขอกราบขอบพระคุณ \textbf{อาจารย์ ดร.ธนภัทร จันทร์เจริญ} อาจารย์ที่ปรึกษาการวิจัย ที่ได้ให้คำปรึกษา คำแนะนำอันทรงคุณค่ายิ่ง ตลอดจนช่วยตรวจสอบ แก้ไขข้อบกพร่อง และชี้แนะแนวคิดระเบียบวิธีวิจัย การออกแบบสถาปัตยกรรมระบบปัญญาประดิษฐ์ทางการสอน และการประเมินผลเชิงประจักษ์อย่างใกล้ชิดและต่อเนื่องด้วยความเมตตายิ่ง

ขอกราบขอบพระคุณผู้เชี่ยวชาญทั้ง 3 ท่าน ได้แก่ ผู้เชี่ยวชาญด้านหลักสูตรและการสอนคอมพิวเตอร์ศึกษา, ผู้เชี่ยวชาญด้านเทคโนโลยีปัญญาประดิษฐ์และสถาปัตยกรรมระบบ, และผู้เชี่ยวชาญด้านการวัดและประเมินผลทางการศึกษา ที่ได้สละเวลาอันมีค่ายิ่งในการตรวจสอบคุณภาพของแผนการจัดการเรียนรู้ APT Model, ชุดกรณีศึกษาจำลองปัญหา, ระบบ AI Persona Simulator, และแบบประเมินรูบริก 6 มิติ พร้อมทั้งให้ข้อเสนอแนะในการปรับปรุงเครื่องมือวิจัยให้มีความเที่ยงตรงและสมบูรณ์ตามหลักวิชาการ

ขอขอบคุณคณาจารย์ประจำสาขาวิชาคอมพิวเตอร์ศึกษา และคณะครุศาสตร์ มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา ทุกท่านที่ได้ประสิทธิ์ประสาทวิชาความรู้และสนับสนุนการดำเนินงานวิจัยในครั้งนี้

ขอขอบคุณนักศึกษาชั้นปีที่ 2 สาขาวิชาคอมพิวเตอร์ศึกษา ผู้เข้าร่วมการวิจัยทุกคนในรายวิชา ED 28203 ฮาร์ดแวร์คอมพิวเตอร์ ระบบปฏิบัติการและเครือข่าย ภาคการศึกษาที่ 1 ปีการศึกษา 2569 ที่ได้ให้ความร่วมมือในการเข้าร่วมกิจกรรมการเรียนรู้ การฝึกปฏิบัติการแก้ปัญหา และการสะท้อนคิดอย่างเต็มกำลังความสามารถ ซึ่งเป็นหัวใจสำคัญที่ทำให้การวิจัยปฏิบัติการในชั้นเรียนครั้งนี้บรรลุผลสำเร็จตามวัตถุประสงค์อย่างงดงาม

คุณค่าและประโยชน์อันพึงมีจากรายงานการวิจัยฉบับนี้ ผู้วิจัยขอมอบเป็นเครื่องบูชาพระคุณบิดา มารดา และบูรพาจารย์ทุกท่านที่ได้อบรมสั่งสอน ตลอดจนผู้มีพระคุณทุกท่านที่มีส่วนช่วยให้การศึกษาวิจัยครั้งนี้สำเร็จสมบูรณ์

\vspace{1.5cm}
\begin{flushright}
กิตติ เชี่ยวชาญ\\
ผู้วิจัย
\end{flushright}
"""

with open("latex/frontmatter/acknowledgements.tex", "w", encoding="utf-8") as f:
    f.write(ack_content)
print("Created latex/frontmatter/acknowledgements.tex")

print("Front matter generation completed!")
