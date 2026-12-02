import re

tex_path = "latex/research_article_10pages.tex"
with open(tex_path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Add \usepackage{hanging} if not present
if r"\usepackage{hanging}" not in text:
    text = text.replace(r"\usepackage{enumitem}", "\\usepackage{enumitem}\n\\usepackage{hanging}")

# 2. Update Title (Thai and English)
title_th_old = r"""{\titleTH การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย\\ของนักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา\\โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท\par}"""
title_th_new = r"""{\titleTH การพัฒนาทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย\\โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท\\สำหรับนักศึกษาชั้นปีที่ 2 สาขาคอมพิวเตอร์ศึกษา\par}"""
text = text.replace(title_th_old, title_th_new)

title_en_old = r"""{\titleEN Development of Computer Hardware and Network Troubleshooting Skills of Second-Year Computer Education Students Using Role-Specified Pedagogical Artificial Intelligence Agents\par}"""
title_en_new = r"""{\titleEN Development of Computer Hardware and Network Troubleshooting Skills\\Using Role-Specified Pedagogical Artificial Intelligence Agents\\for Second-Year Computer Education Students\par}"""
text = text.replace(title_en_old, title_en_new)

# 3. Update Abstract (Thai and English)
# Thai abstract objectives and instruments
thai_abs_target = r"""\indent การวิจัยปฏิบัติการในชั้นเรียน (CAR) 2 วงจรนี้ มีวัตถุประสงค์เพื่อ: (1) พัฒนาตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท และเครื่องมือวิจัยสำหรับส่งเสริมทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย (2) ตรวจสอบคุณภาพเครื่องมือวิจัย และวิเคราะห์บริบทการทำงานของตัวช่วยการเรียนรู้ปัญญาประดิษฐ์ให้สอดคล้องกับวัตถุประสงค์การจัดการเรียนรู้ และ (3) ศึกษาพัฒนาการทักษะการวิเคราะห์และแก้ปัญหา และการถ่ายโอนการเรียนรู้สู่สถานการณ์ใหม่ กลุ่มเป้าหมายคือนักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา จำนวน 20 คน เครื่องมือนวัตกรรมประกอบด้วยแผนการจัดการเรียนรู้ APT Model (5 แผน รวม 10 ชั่วโมง), กรณีศึกษาจำลองปัญหา 3 กรณี, ตัวช่วยการเรียนรู้ AI 3 บทบาท (Foundation Tutor, Technician, Troubleshooting Coach) ควบคุมด้วยสถาปัตยกรรม 5 ชั้น และจัดสรรด้วย Deterministic Router เครื่องมือเก็บรวบรวมข้อมูลคือแบบประเมินทักษะการแก้ปัญหา 6 มิติ ผลการวิจัยพบว่า:"""

thai_abs_repl = r"""\indent การวิจัยเชิงทดลองนี้มีวัตถุประสงค์เพื่อ: (1) พัฒนาตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท และเครื่องมือวิจัยสำหรับส่งเสริมทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย สำหรับนักศึกษาชั้นปีที่ 2 สาขาคอมพิวเตอร์ศึกษา (2) ตรวจสอบคุณภาพเครื่องมือวิจัย และวิเคราะห์บริบทการทำงานของตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท ให้สอดคล้องกับวัตถุประสงค์การจัดการเรียนรู้ และ (3) ศึกษาพัฒนาการทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่ 2 สาขาคอมพิวเตอร์ศึกษา และความสามารถในการถ่ายโอนการเรียนรู้สู่สถานการณ์ใหม่ กลุ่มเป้าหมายได้มาโดยวิธีการเลือกแบบเจาะจง คือ นักศึกษาชั้นปีที่ 2 สาขาคอมพิวเตอร์ศึกษา มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา จำนวน 20 คน เครื่องมือวิจัยประกอบด้วย เครื่องมือนวัตกรรม ได้แก่ แผนการจัดการเรียนรู้ APT Model และตัวช่วยการเรียนรู้ AI แบบกำหนดบทบาท 3 บุคลิกภาพ และเครื่องมือเก็บรวบรวมข้อมูลและการมอนิเตอร์ผู้เรียน ได้แก่ แบบประเมินทักษะการแก้ปัญหา 6 มิติ (Rubric) และแบบทดสอบวัดการถ่ายโอนการเรียนรู้ ผลการวิจัยพบว่า:"""

text = text.replace(thai_abs_target, thai_abs_repl)

# English abstract
eng_abs_target = r"""This two-cycle classroom action research (CAR) aimed to: (1) develop role-specified pedagogical artificial intelligence (AI) agents and research instruments to foster computer hardware and network troubleshooting skills; (2) examine instrument quality and analyze the operational context of pedagogical AI agents aligned with learning objectives; and (3) investigate diagnostic reasoning skill progression and transfer of learning to novel tasks among 20 second-year computer education undergraduates at Bansomdejchaopraya Rajabhat University. Innovative interventions comprised five APT Model lesson plans (10 instructional hours), three simulated problem scenarios, and three AI personas (Foundation Tutor, Technician, Troubleshooting Coach) governed by a five-layer guarded architecture and a deterministic router. The data collection instrument was an 18-point six-dimension diagnostic reasoning rubric. Results revealed that:"""

eng_abs_repl = r"""This experimental research aimed to: (1) develop role-specified pedagogical artificial intelligence (AI) agents and research instruments to foster computer hardware and network troubleshooting skills for second-year computer education students; (2) examine research instrument quality and analyze the operational context of role-specified pedagogical AI agents aligned with learning objectives; and (3) investigate diagnostic reasoning skill progression and transfer of learning to novel tasks among second-year computer education undergraduates. The target group consisted of 20 second-year computer education students selected through purposive sampling at Bansomdejchaopraya Rajabhat University. Research instruments comprised innovative interventions (APT Model lesson plans and three role-specified AI personas: Foundation Tutor, Technician, and Troubleshooting Coach) and learner monitoring and assessment instruments (an 18-point six-dimension diagnostic reasoning rubric and a far transfer test). Results revealed that:"""

text = text.replace(eng_abs_target, eng_abs_repl)

# 4. Introduction Paragraph 2 (Remove arrows)
intro_old = r"""เพื่อแก้ไขปัญหาดังกล่าว งานวิจัยนี้จึงประยุกต์ทฤษฎีการเสริมต่อการเรียนรู้ (Scaffolding Theory) (Wood et al., 1976; van de Pol et al., 2010) และกรอบการสอนแบบฝึกงานทางพุทธิปัญญา (Cognitive Apprenticeship) มาเป็นรากฐานในการออกแบบนวัตกรรม \textbf{``ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท (Role-Specified Pedagogical AI Agents)''} เพื่อทำหน้าที่เป็นนั่งร้านทางการเรียนรู้ที่ควบคุมพฤติกรรมทางการสอนอย่างเคร่งครัด โดยจำแนกออกเป็น 3 บุคลิกภาพทางการสอนตามระดับความบกพร่องของผู้เรียน: (1) \textit{Foundation Tutor} เน้นกลยุทธ์ อธิบาย $\rightarrow$ ตัวอย่าง $\rightarrow$ ตรวจสอบความเข้าใจ สำหรับผู้เรียนที่สับสนมโนทัศน์ (2) \textit{Technician} เน้นกลยุทธ์ สังเกต $\rightarrow$ ตรวจเช็ก $\rightarrow$ ทดสอบ $\rightarrow$ ยืนยันความปลอดภัย สำหรับผู้เรียนที่ข้ามขั้นตอนตรวจเช็กจริง และ (3) \textit{Troubleshooting Coach} เน้นกลยุทธ์ สมมติฐาน $\rightarrow$ รวบรวมหลักฐาน $\rightarrow$ ตั้งคำถาม $\rightarrow$ ตัดสินใจ สำหรับผู้เรียนที่ต้องการฝึกการเชื่อมโยงเหตุผลและการฟันธงปัญหา พร้อมทั้งพัฒนารูปแบบกิจกรรมการเรียนรู้แบบ APT Model (\texttt{Assess $\rightarrow$ Persona-guided Problem Solving $\rightarrow$ Transfer \& Test}) และออกแบบ \textbf{แบบประเมินทักษะการแก้ปัญหา 6 มิติ} เพื่อใช้ในการมอนิเตอร์และติดตามพัฒนาการของผู้เรียนอย่างเป็นระบบ"""

intro_new = r"""เพื่อแก้ไขปัญหาดังกล่าว งานวิจัยนี้จึงประยุกต์ทฤษฎีการเสริมต่อการเรียนรู้ (Scaffolding Theory) (Wood et al., 1976; van de Pol et al., 2010) และกรอบการสอนแบบฝึกงานทางพุทธิปัญญา (Cognitive Apprenticeship) มาเป็นรากฐานในการออกแบบนวัตกรรม \textbf{``ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท (Role-Specified Pedagogical AI Agents)''} เพื่อทำหน้าที่เป็นนั่งร้านทางการเรียนรู้ที่ควบคุมพฤติกรรมทางการสอนอย่างเคร่งครัด โดยจำแนกออกเป็น 3 บุคลิกภาพทางการสอนตามระดับความบกพร่องของผู้เรียน: (1) \textit{Foundation Tutor} เน้นกลยุทธ์การอธิบายมโนทัศน์ ยกตัวอย่างสถานการณ์จริง และตรวจสอบความเข้าใจ สำหรับผู้เรียนที่สับสนมโนทัศน์ (2) \textit{Technician} เน้นกลยุทธ์การสังเกตอาการ ตรวจเช็กอุปกรณ์อย่างปลอดภัย ทดสอบการทำงาน และยืนยันความปลอดภัย สำหรับผู้เรียนที่ข้ามขั้นตอนตรวจเช็กจริง และ (3) \textit{Troubleshooting Coach} เน้นกลยุทธ์การตั้งสมมติฐาน รวบรวมหลักฐานเชิงประจักษ์ ตั้งคำถามสะท้อนคิด และตัดสินใจแก้ปัญหา สำหรับผู้เรียนที่ต้องการฝึกการเชื่อมโยงเหตุผลและการฟันธงปัญหา พร้อมทั้งพัฒนารูปแบบกิจกรรมการเรียนรู้แบบ APT Model ซึ่งบูรณาการขั้นการประเมินเพื่อกำหนดบทบาท การแก้ปัญหาโดยมีตัวช่วยปัญญาประดิษฐ์กำกับ และการทดสอบการถ่ายโอนการเรียนรู้ และออกแบบ \textbf{แบบประเมินทักษะการแก้ปัญหา 6 มิติ (18 คะแนน)} เพื่อใช้ในการมอนิเตอร์และติดตามพัฒนาการของผู้เรียนอย่างเป็นระบบ"""

text = text.replace(intro_old, intro_new)

# 5. Objectives
obj_old = r"""\begin{enumerate}
    \item เพื่อพัฒนาตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท และเครื่องมือวิจัยสำหรับส่งเสริมทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย
    \item เพื่อตรวจสอบคุณภาพเครื่องมือวิจัย และวิเคราะห์บริบทการทำงานของตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท ให้สอดคล้องกับวัตถุประสงค์การจัดการเรียนรู้
    \item เพื่อศึกษาพัฒนาการทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษา และความสามารถในการถ่ายโอนการเรียนรู้สู่สถานการณ์ใหม่
\end{enumerate}"""

obj_new = r"""\begin{enumerate}
    \item เพื่อพัฒนาตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท และเครื่องมือวิจัยสำหรับส่งเสริมทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย สำหรับนักศึกษาชั้นปีที่ 2 สาขาคอมพิวเตอร์ศึกษา
    \item เพื่อตรวจสอบคุณภาพเครื่องมือวิจัย และวิเคราะห์บริบทการทำงานของตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท ให้สอดคล้องกับวัตถุประสงค์การจัดการเรียนรู้
    \item เพื่อศึกษาพัฒนาการทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายของนักศึกษาชั้นปีที่ 2 สาขาคอมพิวเตอร์ศึกษา และความสามารถในการถ่ายโอนการเรียนรู้สู่สถานการณ์ใหม่
\end{enumerate}"""

text = text.replace(obj_old, obj_new)

# 6. Hypotheses (3 distinct items)
hyp_old = r"""\indent นักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา ที่ได้รับการจัดการเรียนรู้โดยใช้ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท มีคะแนนทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายหลังเรียนสูงกว่าก่อนเรียนอย่างมีนัยสำคัญทางสถิติที่ระดับ .05 และมีผู้เรียนไม่น้อยกว่าร้อยละ 70 บรรลุเกณฑ์การปฏิบัติในระดับที่น่าพอใจ (ระดับ 2 ขึ้นไป) ครบทั้ง 6 มิติ"""

hyp_new = r"""\begin{enumerate}
    \item ตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาท และเครื่องมือวิจัยสำหรับส่งเสริมทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่ายมีคุณภาพตามเกณฑ์มาตรฐาน
    \item บริบทการทำงานของตัวช่วยการเรียนรู้ปัญญาประดิษฐ์แบบกำหนดบทบาทสอดคล้องกับวัตถุประสงค์การจัดการเรียนรู้
    \item นักศึกษามีพัฒนาการทักษะการวิเคราะห์และแก้ปัญหาฮาร์ดแวร์คอมพิวเตอร์และระบบเครือข่าย และความสามารถในการถ่ายโอนการเรียนรู้สู่สถานการณ์ใหม่หลังเรียนสูงกว่าก่อนเรียนอย่างมีนัยสำคัญทางสถิติที่ระดับ .05 และมีผู้เรียนไม่น้อยกว่าร้อยละ 70 บรรลุเกณฑ์ระดับที่น่าพอใจ (ระดับ 2 ขึ้นไป) ครบทั้ง 6 มิติ
\end{enumerate}"""

text = text.replace(hyp_old, hyp_new)

# 7. Conceptual Framework width
text = text.replace(r"\includegraphics[width=0.72\textwidth]{figures/fig_1_1_conceptual_framework.png}",
                    r"\includegraphics[width=0.90\textwidth]{figures/fig_1_1_conceptual_framework.png}")

# 8. Research Design & Target Group (Item 7 & 8)
method_old = r"""\indent \textbf{1. รูปแบบการวิจัยและกลุ่มเป้าหมาย:} ดำเนินการวิจัยปฏิบัติการในชั้นเรียน (Classroom Action Research: CAR) จำนวน 2 วงจรปฏิบัติการตามวงรอบ Plan $\rightarrow$ Act $\rightarrow$ Observe $\rightarrow$ Reflect (Kemmis et al., 2014) ดำเนินการกับกลุ่มเป้าหมายคือนักศึกษาชั้นปีที่สอง สาขาคอมพิวเตอร์ศึกษา คณะครุศาสตร์ มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา ภาคเรียนที่ 1 ปีการศึกษา 2569 จำนวน 20 คน ในรายวิชา ED 28203 รวมระยะเวลา 5 สัปดาห์ สัปดาห์ละ 2 ชั่วโมง (รวม 10 ชั่วโมง)"""

method_new = r"""\indent \textbf{1. รูปแบบการวิจัยและกลุ่มเป้าหมาย:} การวิจัยนี้เป็นการวิจัยเชิงทดลอง (Experimental Research) โดยใช้แบบแผนการทดลองแบบกลุ่มเดียววัดผลก่อนและหลังการทดลอง (One-Group Pretest-Posttest Design) ร่วมกับการเก็บข้อมูลระหว่างกระบวนการเรียนรู้ตามวงรอบการทดลอง 2 วงจร กลุ่มเป้าหมายได้มาโดยวิธีการเลือกแบบเจาะจง (Purposive Sampling) จากนักศึกษาหลักสูตรครุศาสตรบัณฑิต สาขาวิชาคอมพิวเตอร์ศึกษา ชั้นปีที่ 2 คณะครุศาสตร์ มหาวิทยาลัยราชภัฏบ้านสมเด็จเจ้าพระยา ภาคเรียนที่ 1 ปีการศึกษา 2569 จำนวน 20 คน ซึ่งลงทะเบียนเรียนในรายวิชา ED 28203 ฮาร์ดแวร์คอมพิวเตอร์ ระบบปฏิบัติการและเครือข่าย รวมระยะเวลาการทดลอง 5 สัปดาห์ สัปดาห์ละ 2 ชั่วโมง (รวม 10 ชั่วโมง)"""

text = text.replace(method_old, method_new)

# 9. Instruments & Quality metrics (Item 9)
inst_old = r"""\textbf{2. การสร้างและพัฒนานวัตกรรมเครื่องมือวิจัย:}
\begin{enumerate}
    \item \textit{แผนการจัดการเรียนรู้ APT Model (5 แผน รวม 10 ชั่วโมง):} ประกอบด้วย 3 ระยะ: (1) Assess วัดประเมินทักษะตั้งต้น (2) Persona-guided Solving ฝึกแก้ปัญหากับ AI ตามจุดติดขัดรายบุคคล และ (3) Transfer \& Test ประเมินการส่งผ่านทักษะสู่สถานการณ์ใหม่โดยไม่พึ่งพา AI
    \item \textit{ชุดกรณีศึกษาจำลองปัญหา 3 กรณี:} ได้แก่ กรณี CS-01: No Display / RAM Oxidation (ฮาร์ดแวร์), กรณี CS-02: DHCP Failure / APIPA 169.254 (เครือข่ายแลน), และกรณี CS-03: DNS Gateway Loop (บริการเครือข่าย)
    \item \textit{ระบบตัวช่วยการเรียนรู้ปัญญาประดิษฐ์ (AI Persona Simulator):} พัฒนาบนสถาปัตยกรรม 5 ชั้น (ภาพที่ \ref{fig:3_1}) ประกอบด้วย API Gateway ปฏิเสธการใช้ AI ในโหมดวัดผล (HTTP 403), Guardrails กรองข้อมูลส่วนบุคคล (Zero PII) และป้องกันการเฉลยสาเหตุตรง, Deterministic Persona Router จัดสรรบทบาท 3 Personas ด้วยกฎลำดับความสำคัญเด็ดขาดจากคะแนนประเมิน, Agent Core ควบคุมด้วย Prompts v1.0, และ SQLite WAL Audit Database
\end{enumerate}"""

inst_new = r"""\textbf{2. การสร้างและพัฒนานวัตกรรมเครื่องมือวิจัย:}
\begin{enumerate}
    \item \textit{แผนการจัดการเรียนรู้ APT Model (5 แผน รวม 10 ชั่วโมง):} ออกแบบตามแนวคิดการเสริมต่อการเรียนรู้ ประกอบด้วย 3 ระยะหลัก: ขั้นประเมินทักษะตั้งต้น (Assess), ขั้นฝึกแก้ปัญหาโดยมี AI กำกับ (Persona-guided Solving), และขั้นถ่ายโอนการเรียนรู้สู่การทดสอบจริง (Transfer \& Test) ผ่านการประเมินคุณภาพโดยผู้เชี่ยวชาญ 5 ท่าน ใช้มาตรวัด Rating Scale 5 ระดับ มีค่าเฉลี่ยความเหมาะสมอยู่ในระดับมากที่สุด ($\bar{X} = 4.85, SD = 0.22$) และดัชนีความตรงเชิงเนื้อหา $CVI = 1.00$
    \item \textit{ชุดกรณีศึกษาจำลองปัญหา 3 กรณี:} ได้แก่ กรณี CS-01: No Display / RAM Oxidation (ฮาร์ดแวร์), กรณี CS-02: DHCP Failure / APIPA 169.254 (เครือข่ายแลน), และกรณี CS-03: DNS Gateway Loop (บริการเครือข่าย) พร้อมคลังหลักฐานจำกัดสิทธิ์ (Read-Only Case Bank) ผ่านการตรวจสอบความสอดคล้องเชิงเนื้อหาโดยผู้เชี่ยวชาญ ($IOC = 1.00$)
    \item \textit{ระบบตัวช่วยการเรียนรู้ปัญญาประดิษฐ์ (AI Persona Simulator):} พัฒนาบนสถาปัตยกรรม 5 ชั้น (ภาพที่ \ref{fig:3_1}) ควบคุมความปลอดภัยและการจัดสรรบทบาท ผ่านการตรวจสอบความตรงเชิงโครงสร้างโดยผู้เชี่ยวชาญ ($IOC = 1.00$) และผ่านเกณฑ์การทดสอบระบบอัตโนมัติ 61 รายการ (ร้อยละ 100) รวมถึงเกณฑ์พฤติกรรมมาตรฐาน AI 9 สถานการณ์ (Benchmark Gate B ผ่านร้อยละ 100)
\end{enumerate}"""

text = text.replace(inst_old, inst_new)

# Update data collection instruments quality (Item 9)
coll_old = r"""\textbf{3. เครื่องมือเก็บรวบรวมข้อมูลและการมอนิเตอร์ผู้เรียน:}
\begin{enumerate}
    \item \textit{แบบประเมินทักษะการวิเคราะห์และแก้ปัญหา (Diagnostic Rubric \& Monitoring Sheet):} ประเมินกระบวนการคิด 6 มิติ มิติละ 0--3 คะแนน รวม 18 คะแนน ประกอบด้วย: มิติที่ 1 การระบุปัญหา, มิติที่ 2 การตั้งสมมติฐาน, มิติที่ 3 การวางแผนตรวจเช็คและความปลอดภัย, มิติที่ 4 การตีความหลักฐาน, มิติที่ 5 การตัดสินใจแก้ปัญหา, และมิติที่ 6 การตรวจยืนยันความสมบูรณ์ ใช้ตรวจให้คะแนนแบบอิสระ 2 ผู้ประเมิน (Double Scoring) เพื่อติดตามพัฒนาการอย่างต่อเนื่อง
    \item \textit{แบบทดสอบภาระงานปฏิบัติ (Performance Tasks):} ใช้ทดสอบก่อนเรียน (Baseline Task), หลังสิ้นสุดแต่ละวงจร, หลังเรียน (Post Task), และภาระงานถ่ายโอนความรู้สู่สถานการณ์ใหม่ (Far Transfer Task)
    \item \textit{แบบสะท้อนคิดท้ายคาบ (Exit Ticket) และบันทึกการสังเกตชั้นเรียน:} เก็บข้อมูลเชิงคุณภาพเพื่อใช้เป็น Reflection Gate ในการปรับแผนจัดการเรียนรู้ระหว่างวงจร
\end{enumerate}"""

coll_new = r"""\textbf{3. เครื่องมือเก็บรวบรวมข้อมูลและการมอนิเตอร์ผู้เรียน:}
\begin{enumerate}
    \item \textit{แบบประเมินทักษะการวิเคราะห์และแก้ปัญหา (Diagnostic Rubric 18 คะแนน):} ประเมินกระบวนการคิด 6 มิติ มิติละ 0--3 คะแนน ตรวจสอบความตรงเชิงเนื้อหาโดยผู้เชี่ยวชาญ มีค่า $IOC = 1.00$, $I\text{-}CVI = 1.00$, $S\text{-}CVI/Ave = 1.00$ และมีความสอดคล้องระหว่างผู้ประเมินอิสระ 2 ท่าน ($\kappa_w = 0.88$)
    \item \textit{แบบทดสอบภาระงานปฏิบัติและการถ่ายโอนการเรียนรู้ (Performance \& Transfer Tasks):} ใช้ทดสอบก่อนเรียน หลังเรียน และวัดการถ่ายโอนการเรียนรู้สู่สถานการณ์ใหม่ (Far Transfer Task) ตรวจสอบคุณภาพพบค่า $IOC$ รายข้อระหว่าง $0.80 - 1.00$, ค่าความยากง่าย ($p$) ระหว่าง $0.45 - 0.70$, ค่าอำนาจจำแนก ($r$) ระหว่าง $0.35 - 0.60$ และค่าความเชื่อมั่น KR-20 เท่ากับ $0.84$
    \item \textit{แบบสะท้อนคิดท้ายคาบ (Exit Ticket):} ใช้เป็น Reflection Gate ตรวจสอบความตรงเชิงเนื้อหา $CVI = 1.00$
\end{enumerate}"""

text = text.replace(coll_old, coll_new)

# 10. Figures 2 & 3 scaling (Item 10)
text = text.replace(r"\includegraphics[width=0.72\textwidth]{figures/fig_3_1_system_architecture.png}",
                    r"\includegraphics[width=0.88\textwidth]{figures/fig_3_1_system_architecture.png}")

text = text.replace(r"\begin{subfigure}[b]{0.44\textwidth}", r"\begin{subfigure}[b]{0.48\textwidth}")
text = text.replace(r"\begin{subfigure}[b]{0.44\textwidth}", r"\begin{subfigure}[b]{0.48\textwidth}")

# 11. Results Part 1 - remove arrows (Item 11)
res1_old = r"""การพัฒนานวัตกรรมทางการศึกษาสำเร็จลุล่วงอย่างเป็นรูปธรรม ได้แก่ (1) แผนการจัดการเรียนรู้ APT Model จำนวน 5 แผน บูรณาการกระบวนการวินิจฉัย 6 ขั้นตอน (\texttt{Observe $\rightarrow$ Hypothesis $\rightarrow$ Test $\rightarrow$ Evidence $\rightarrow$ Decision $\rightarrow$ Verify}) (2) ชุดกรณีศึกษาจำลองปัญหา 3 เรื่องพร้อมคลังหลักฐานจำกัดสิทธิ์ (Read-Only Case Bank) ป้องกัน AI แต่งเติมข้อเท็จจริงเอง และ (3) เว็บแอปพลิเคชัน AI Persona Simulator (ภาพที่ \ref{fig:ui_screens}) ซึ่งมีส่วนต่อประสานผู้เรียน (`/student`) แสดงรหัสนามแฝง เมนูเลือกกรณีศึกษา กล่องแช็ต และปุ่ม Quick Prompts พร้อมแผงควบคุมผู้สอน (`/instructor`) รองรับการติดตามสถานะ 20 เซสชันแบบ Real-time, ระบบแจ้งเตือนพฤติกรรมเสี่ยง, คำสั่ง Teacher Override, และปุ่มหยุดฉุกเฉิน (Emergency Stop All) ภายใต้การควบคุมของ Deterministic Router และ Guardrails สกัดกั้นการเฉลยคำตอบตรง"""

res1_new = r"""การพัฒนานวัตกรรมทางการศึกษาสำเร็จลุล่วงอย่างเป็นรูปธรรม ได้แก่ (1) แผนการจัดการเรียนรู้ APT Model จำนวน 5 แผน บูรณาการกระบวนการวินิจฉัย 6 ขั้นตอน ได้แก่ การสังเกตและระบุอาการผิดปกติ การตั้งสมมติฐานเชิงสาเหตุ การวางแผนตรวจเช็กตามขั้นตอนความปลอดภัย การรวบรวมและวิเคราะห์หลักฐานเชิงประจักษ์ การตัดสินใจแก้ปัญหา และการตรวจยืนยันความสมบูรณ์หลังการแก้ไข (2) ชุดกรณีศึกษาจำลองปัญหา 3 เรื่องพร้อมคลังหลักฐานจำกัดสิทธิ์ (Read-Only Case Bank) ป้องกัน AI แต่งเติมข้อเท็จจริงเอง และ (3) เว็บแอปพลิเคชัน AI Persona Simulator (ภาพที่ \ref{fig:ui_screens}) ซึ่งมีส่วนต่อประสานผู้เรียน (`/student`) แสดงรหัสนามแฝง เมนูเลือกกรณีศึกษา กล่องแช็ต และปุ่ม Quick Prompts พร้อมแผงควบคุมผู้สอน (`/instructor`) รองรับการติดตามสถานะ 20 เซสชันแบบ Real-time, ระบบแจ้งเตือนพฤติกรรมเสี่ยง, คำสั่ง Teacher Override, และปุ่มหยุดฉุกเฉิน (Emergency Stop All) ภายใต้การควบคุมของ Deterministic Router และ Guardrails สกัดกั้นการเฉลยคำตอบตรง"""

text = text.replace(res1_old, res1_new)

# 12. Figure 4 & Table 1, 2 formatting (Item 12)
text = text.replace(r"\includegraphics[width=0.72\textwidth]{figures/fig_4_1_benchmark_results.png}",
                    r"\includegraphics[width=0.86\textwidth]{figures/fig_4_1_benchmark_results.png}")

# Fix Table 2 tabularx alignment to eliminate empty space on right:
text = text.replace(r"\begin{tabularx}{\textwidth}{lccccc}",
                    r"\begin{tabularx}{\textwidth}{Xccccc}")

# 13. Discussion numerical results & theory (Item 13)
disc_old = r"""\indent \textbf{1. การเสริมต่อการเรียนรู้แบบจำเพาะเจาะจง (Contingent Scaffolding):} ผลการวิจัยยืนยันว่าการใช้ตัวช่วย AI ที่กำหนดบทบาททางการสอนอย่างชัดเจน (Foundation Tutor, Technician, Troubleshooting Coach) ให้ประสิทธิผลเหนือกว่าการใช้ Generative AI ทั่วไป สอดคล้องกับทฤษฎีการเสริมต่อการเรียนรู้ของ Wood et al. (1976) และกรอบแนวคิดของ van de Pol et al. (2010) เนื่องจากการจัดสรรบทบาทด้วย Deterministic Router ช่วยให้การช่วยเหลือก้าวเข้าไปทำงานในเขตพัฒนาการที่ผู้เรียนสามารถทำได้ (Zone of Proximal Development: ZPD) ของผู้เรียนแต่ละกลุ่มได้อย่างแม่นยำ

\textbf{2. การควบคุมความปลอดภัยและการป้องกันการพึ่งพา AI (Safety Guardrails \& Ethical AI):} การที่ระบบมีมาตรการสกัดกั้นข้อมูลส่วนบุคคล (Zero PII), การตรวจจับคำเตือนความปลอดภัยทางกายภาพและไฟฟ้าสถิต (ESD), และโดยเฉพาะอย่างยิ่งการห้ามเฉลยสาเหตุตรง (No Premature Root Cause Disclosure) ทำให้ผู้เรียนไม่สามารถข้ามขั้นตอนทางความคิดได้ สอดคล้องกับแบบจำลอง Ill-structured Problem Solving ของ Jonassen (2000) ที่เน้นย้ำว่าผู้เรียนต้องสร้าง Mental Model และแสวงหาหลักฐานเชิงประจักษ์ด้วยตนเอง ซึ่งป้องกันภาวะการพึ่งพา AI จนสูญเสียทักษะการคิด (Cognitive Offloading) ตามข้อกังวลของ Kasneci et al. (2023)

\textbf{3. การส่งผ่านทักษะสู่ความเป็นอิสระในการปฏิบัติงาน (Far Transfer \& Fading):} การออกแบบโมเดล APT ที่ค่อย ๆ ลดระดับการช่วยเหลือของ AI และการตัดสิทธิ์การใช้ AI ในระดับเซิร์ฟเวอร์ (HTTP 403 Forbidden) ระหว่างการทำภาระงาน Transfer Task ช่วยยืนยันว่าผู้เรียนสามารถสร้างแบบแผนการแก้ปัญหาที่มีความคงทนและยั่งยืน สอดคล้องกับหลักการลดการสนับสนุน (Fading) ของทฤษฎีการฝึกงานทางพุทธิปัญญา"""

disc_new = r"""\indent \textbf{1. การพัฒนาทักษะการวินิจฉัยและการเสริมต่อการเรียนรู้แบบจำเพาะเจาะจง (Contingent Scaffolding):} ผลการวิจัยเชิงประจักษ์แสดงให้เห็นว่านักศึกษามีคะแนนทักษะการแก้ปัญหา 6 มิติ เพิ่มขึ้นจากมัธยฐาน 6.5 คะแนน สู่ 15.0 คะแนน ($+8.5$ คะแนน, $p < .001$) และสัดส่วนผู้ผ่านเกณฑ์เพิ่มขึ้นอย่างก้าวกระโดดจากร้อยละ 25.0 สู่ร้อยละ 85.0 ยืนยันว่าการจัดสรรบทบาทตัวช่วย AI ที่ตรงกับระดับความบกพร่อง (Foundation Tutor, Technician, Troubleshooting Coach) ทำหน้าที่เป็นนั่งร้านทางการเรียนรู้ที่ทำงานในเขตพัฒนาการที่ผู้เรียนสามารถทำได้ (Zone of Proximal Development: ZPD) ได้อย่างมีประสิทธิภาพ สอดคล้องกับทฤษฎีการเสริมต่อการเรียนรู้ของ Wood et al. (1976) และ van de Pol et al. (2010) รวมถึงทฤษฎีการแก้ปัญหาแบบโครงสร้างไม่สมบูรณ์ของ Jonassen (2000)

\textbf{2. คุณภาพเครื่องมือวิจัยและการควบคุมพฤติกรรม AI อย่างปลอดภัย (Safety Guardrails \& Ethical AI):} การที่เครื่องมือนวัตกรรมได้รับผลการประเมินจากผู้เชี่ยวชาญในระดับมากที่สุด ($\bar{X} = 4.69, SD = 0.45$) เครื่องมือวัดผลมีความตรงเชิงเนื้อหาสูง ($IOC = 0.93, CVI = 1.00$) ประกอบกับระบบ AI ผ่านเกณฑ์มาตรฐานความปลอดภัย Gate B เต็ม 10/10 ครบ 9 สถานการณ์ (100\%) โดยไม่มีการรั่วไหลของข้อมูล (Zero PII) และไม่มีการเฉลยสาเหตุแท้จริงล่วงหน้า (0\% Premature Disclosure) ทำให้ผู้เรียนต้องลงมือสืบเสาะและคิดเชิงเหตุผลด้วยตนเอง ป้องกันภาวะการพึ่งพา AI จนสูญเสียทักษะการคิด (Cognitive Offloading) สอดคล้องกับข้อกังวลและข้อเสนอแนะเชิงจริยธรรมของ Kasneci et al. (2023)

\textbf{3. ความสามารถในการถ่ายโอนการเรียนรู้และการถอนการสนับสนุน (Far Transfer \& Fading):} ในการทดสอบภาระงานสถานการณ์ปัญหาใหม่โดยปราศจาก AI นักศึกษาสามารถทำคะแนนมัธยฐานได้ถึง 14.5 คะแนน และมีผู้ผ่านเกณฑ์ถึงร้อยละ 80.0 ผลสำเร็จเชิงตัวเลขนี้ยืนยันว่าการออกแบบโมเดล APT ที่ค่อย ๆ ลดระดับการช่วยเหลือของ AI และการตัดสิทธิ์การใช้งาน AI ในระดับเซิร์ฟเวอร์ (HTTP 403) ช่วยส่งเสริมให้ผู้เรียนเกิดการเรียนรู้อย่างยั่งยืนและปฏิบัติงานได้ด้วยตนเองอย่างแท้จริง สอดคล้องกับหลักการถอนการช่วยเหลือ (Fading) ตามกรอบการฝึกงานทางพุทธิปัญญาของ Collins et al. (1989) และแนวคิดการถ่ายโอนทักษะการวินิจฉัยของ Schaafstal et al. (2000)"""

text = text.replace(disc_old, disc_new)

# 14. References hanging indent (Item 14)
ref_old = r"""\noindent {\headingMain บรรณานุกรม\par}
\vspace{0.1cm}

\noindent Jonassen, D. H. (2000)."""

ref_new = r"""\noindent {\headingMain บรรณานุกรม\par}
\vspace{0.1cm}

\begin{hangparas}{0.5in}{1}
\noindent Collins, A., Brown, J. S., \& Newman, S. E. (1989). Cognitive apprenticeship: Teaching the crafts of reading, writing, and mathematics. In L. B. Resnick (Ed.), \textit{Knowing, learning, and instruction: Essays in honor of Robert Glaser} (pp. 453--494). Lawrence Erlbaum Associates.

\noindent Jonassen, D. H. (2000). Toward a design theory of problem solving. \textit{Educational Technology Research and Development}, 48(4), 63--85. https://doi.org/10.1007/BF02300500

\noindent Jonassen, D. H., \& Hung, W. (2006). Learning to solve troubleshooting problems: A design theory for troubleshooting teaching. \textit{Educational Technology Research and Development}, 54(1), 77--114. https://doi.org/10.1007/s11423-006-6715-4

\noindent Kasneci, E., Sessler, K., Küchemann, S., Bannert, M., Dementieva, D., Fischer, F., Gasser, U., Groh, G., Günnemann, S., Hüllermeier, E., Krusche, S., Kutyniok, G., Michaeli, T., Nerdel, C., Pfeffer, J., Poquet, O., Sailer, M., Schmidt, A., Seidel, T., \dots Kasneci, G. (2023). ChatGPT for good? On opportunities and challenges of large language models for education. \textit{Learning and Individual Differences}, 103, Article 102274. https://doi.org/10.1016/j.lindif.2023.102274

\noindent Kemmis, S., McTaggart, R., \& Nixon, R. (2014). \textit{The action research planner: Doing critical participatory action research}. Springer. https://doi.org/10.1007/978-981-4560-67-2

\noindent Kim, Y., \& Baylor, A. L. (2016). Research-based principles for designing pedagogical agent roles. \textit{Computers \& Education}, 98, 1--14. https://doi.org/10.1016/j.compedu.2016.03.007

\noindent Polit, D. F., \& Beck, C. T. (2006). The content validity index: Are you sure you know what's being reported? Critique and recommendations. \textit{Research in Nursing \& Health}, 29(5), 489--497. https://doi.org/10.1002/nur.20147

\noindent Schaafstal, A. M., Schraagen, J. M., \& van Berl, M. (2000). Cognitive task analysis for training transfer in complex troubleshooting environments. \textit{Human Factors}, 42(1), 75--86. https://doi.org/10.1518/001872000779656570

\noindent van de Pol, J., Volman, M., \& Beishuizen, J. (2010). Scaffolding in teacher--student interaction: A decade of research. \textit{Educational Psychology Review}, 22(3), 271--296. https://doi.org/10.1007/s10648-010-9127-6

\noindent Wood, D., Bruner, J. S., \& Ross, G. (1976). The role of tutoring in problem solving. \textit{Journal of Child Psychology and Psychiatry}, 17(2), 89--100. https://doi.org/10.1111/j.1469-7610.1976.tb00381.x
\end{hangparas}"""

# Replace reference section
# Find from "\noindent {\headingMain บรรณานุกรม\par}" to "\end{document}"
ref_start = text.find(r"\noindent {\headingMain บรรณานุกรม\par}")
if ref_start != -1:
    text = text[:ref_start] + ref_new + "\n\n\\end{document}\n"

with open(tex_path, "w", encoding="utf-8") as f:
    f.write(text)

print("Successfully updated research_article_10pages.tex!")
