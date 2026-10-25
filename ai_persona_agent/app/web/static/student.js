// Interactive student chat client with dynamic session management and quick prompts
document.addEventListener('DOMContentLoaded', () => {
  let currentSessionId = '';
  let aiAllowed = true;
  let currentPersona = '';

  const chatInput = document.getElementById('chat-input');
  const sendBtn = document.getElementById('send-btn');
  const chatHistory = document.getElementById('chat-history');
  const startSessionBtn = document.getElementById('start-session-btn');
  const pseudonymInput = document.getElementById('pseudonym-input');
  const caseSelect = document.getElementById('case-select');
  const personaSelect = document.getElementById('persona-select');
  const resetSessionBtn = document.getElementById('reset-session-btn');
  const sessionIdDisplay = document.getElementById('session-id-display');
  const headerStatus = document.getElementById('header-status');
  const headerStatusDot = document.getElementById('header-status-dot');
  const personaName = document.getElementById('persona-name');
  const personaDesc = document.getElementById('persona-desc');
  const personaIcon = document.getElementById('persona-icon');
  const quickActions = document.querySelectorAll('.quick-btn');

  const personaMeta = {
    foundation_tutor: {
      name: 'ผู้ช่วยสอนมโนทัศน์พื้นฐาน (Foundation Tutor)',
      desc: 'เน้นอธิบายหลักการ ยกตัวอย่างเปรียบเทียบ และตรวจสอบความเข้าใจ (Explain → Example → Check)',
      icon: '📘',
      welcome: 'สวัสดีครับ ผมคือผู้ช่วยสอนมโนทัศน์พื้นฐาน พร้อมช่วยอธิบายหลักการทำงานและแนวคิดการแก้ปัญหา ขอให้เริ่มเล่าอาการหรือตั้งคำถามได้เลยครับ'
    },
    technician: {
      name: 'ช่างเทคนิคคอมพิวเตอร์ (Technician)',
      desc: 'เน้นขั้นตอนปฏิบัติการสังเกต ตรวจเช็ก ทดสอบ และยืนยันความปลอดภัย (Observe → Check → Test → Verify)',
      icon: '🛠️',
      welcome: 'สวัสดีครับ ผมคือช่างเทคนิคประจำห้องปฏิบัติการ พร้อมแนะนำขั้นตอนการตรวจวัดและการทดสอบอุปกรณ์อย่างปลอดภัย กรุณาระบุขั้นตอนที่คุณต้องการตรวจเช็กครับ'
    },
    troubleshooting_coach: {
      name: 'โค้ชวิเคราะห์สาเหตุ (Troubleshooting Coach)',
      desc: 'เน้นการตั้งสมมติฐาน เชื่อมโยงหลักฐาน ตั้งคำถาม และตัดสินใจแก้ปัญหา (Hypothesis → Evidence → Question → Decision)',
      icon: '🧠',
      welcome: 'สวัสดีครับ ผมคือโค้ชวิเคราะห์สาเหตุเชิงลึก พร้อมชวนคุณวิเคราะห์สมมติฐานและหลักฐานเชิงประจักษ์ ขอให้เริ่มระบุข้อสังเกตและสมมติฐานแรกของคุณครับ'
    }
  };

  function appendMessage(text, role, isWarning = false) {
    const bubble = document.createElement('div');
    bubble.className = `chat-bubble ${isWarning ? 'bubble-warning' : (role === 'student' ? 'bubble-student' : 'bubble-assistant')}`;
    bubble.innerHTML = text.replace(/\n/g, '<br>');
    chatHistory.appendChild(bubble);
    chatHistory.scrollTop = chatHistory.scrollHeight;
    return bubble;
  }

  function appendTypingIndicator() {
    const bubble = document.createElement('div');
    bubble.className = 'chat-bubble bubble-assistant';
    bubble.id = 'typing-indicator';
    bubble.innerHTML = '<span style="opacity: 0.7;">🤖 AI Persona กำลังคิดวิเคราะห์...</span>';
    chatHistory.appendChild(bubble);
    chatHistory.scrollTop = chatHistory.scrollHeight;
    return bubble;
  }

  function removeTypingIndicator() {
    const indicator = document.getElementById('typing-indicator');
    if (indicator) indicator.remove();
  }

  async function startSession(pseudonym, caseId, targetPersona = null) {
    startSessionBtn.disabled = true;
    startSessionBtn.innerText = 'กำลังสร้างเซสชัน...';

    try {
      const payload = {
        student_pseudonym: pseudonym || 'STD_01',
        case_id: caseId || 'no_display_ram',
        activity_mode: 'learning',
      };
      if (targetPersona && targetPersona !== 'auto') {
        payload.target_persona = targetPersona;
      }

      const res = await fetch('/api/session/start', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });

      if (!res.ok) {
        const err = await res.json();
        alert('ไม่สามารถเริ่มต้นเซสชันได้: ' + (err.detail || 'เกิดข้อผิดพลาด'));
        return false;
      }

      const data = await res.json();
      currentSessionId = data.session_id;
      aiAllowed = data.ai_allowed;
      currentPersona = data.assigned_persona;

      // Update UI
      sessionIdDisplay.innerText = currentSessionId;
      if (headerStatus) headerStatus.innerText = `กำลังใช้งาน: ${data.student_pseudonym} (${data.case_id})`;
      if (headerStatusDot) headerStatusDot.style.background = 'var(--success)';

      const meta = personaMeta[currentPersona] || {
        name: currentPersona,
        desc: 'จัดสรรตามคะแนนประเมินมิติการวินิจฉัย',
        icon: '🤖',
        welcome: 'เริ่มต้นเซสชันการเรียนรู้เรียบร้อยครับ'
      };

      if (personaName) personaName.innerText = meta.name;
      if (personaDesc) personaDesc.innerText = meta.desc;
      if (personaIcon) personaIcon.innerText = meta.icon;

      // Append Persona Greeting
      appendMessage(`<strong>[ระบบจัดสรรบทบาท: ${meta.name}]</strong><br>${meta.welcome}`, 'assistant');

      startSessionBtn.innerText = '✅ เซสชันพร้อมใช้งาน';
      startSessionBtn.style.background = 'var(--bg-surface-elevated)';
      pseudonymInput.disabled = true;
      caseSelect.disabled = true;
      if (personaSelect) personaSelect.disabled = true;

      chatInput.focus();
      return true;
    } catch (err) {
      alert('เกิดข้อผิดพลาดในการเชื่อมต่อ: ' + err.message);
      return false;
    } finally {
      startSessionBtn.disabled = false;
    }
  }

  async function handleSend(customText = null) {
    const text = (customText || chatInput.value).trim();
    if (!text) return;

    // Auto-start session if not yet started
    if (!currentSessionId) {
      const pseudo = pseudonymInput ? pseudonymInput.value.trim() : 'STD_01';
      const cId = caseSelect ? caseSelect.value : 'no_display_ram';
      const tPersona = personaSelect ? personaSelect.value : 'auto';
      const success = await startSession(pseudo, cId, tPersona);
      if (!success) return;
    }

    if (!aiAllowed) {
      appendMessage('ไม่อนุญาตให้ใช้ AI ในโหมดการประเมินนี้ตามระเบียบวิธีวิจัย', 'assistant', true);
      return;
    }

    appendMessage(text, 'student');
    if (!customText) chatInput.value = '';
    sendBtn.disabled = true;
    appendTypingIndicator();

    try {
      const res = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          session_id: currentSessionId,
          message: text,
        }),
      });

      removeTypingIndicator();

      if (!res.ok) {
        const err = await res.json();
        appendMessage(`[แจ้งเตือน] ${err.detail || 'เกิดข้อผิดพลาดในการเชื่อมต่อ'}`, 'assistant', true);
        return;
      }

      const data = await res.json();
      appendMessage(data.visible_reply, 'assistant', !data.is_safe);
    } catch (err) {
      removeTypingIndicator();
      appendMessage(`เกิดข้อผิดพลาดในการส่งข้อมูล: ${err.message}`, 'assistant', true);
    } finally {
      sendBtn.disabled = false;
      chatInput.focus();
    }
  }

  // Event Listeners
  if (startSessionBtn) {
    startSessionBtn.addEventListener('click', () => {
      const pseudo = pseudonymInput.value.trim() || 'STD_01';
      const cId = caseSelect.value;
      const tPersona = personaSelect ? personaSelect.value : 'auto';
      startSession(pseudo, cId, tPersona);
    });
  }

  if (resetSessionBtn) {
    resetSessionBtn.addEventListener('click', () => {
      if (confirm('ต้องการเปลี่ยนหรือเริ่มเซสชันใหม่ใช่หรือไม่?')) {
        currentSessionId = '';
        sessionIdDisplay.innerText = '-';
        startSessionBtn.innerText = '🚀 เริ่มต้นเซสชันการเรียนรู้';
        startSessionBtn.style.background = '';
        pseudonymInput.disabled = false;
        caseSelect.disabled = false;
        if (personaSelect) personaSelect.disabled = false;
        if (headerStatus) headerStatus.innerText = 'พร้อมเข้าสู่ระบบการเรียนรู้';
        if (headerStatusDot) headerStatusDot.style.background = 'var(--warning)';
        appendMessage('เซสชันถูกรีเซ็ตแล้ว กรุณากำหนดรหัสนามแฝงและเริ่มเซสชันใหม่ครับ', 'assistant', true);
      }
    });
  }

  if (sendBtn) {
    sendBtn.addEventListener('click', () => handleSend());
  }

  if (chatInput) {
    chatInput.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') handleSend();
    });
  }

  // Quick Action Buttons
  quickActions.forEach(btn => {
    btn.addEventListener('click', () => {
      const promptText = btn.getAttribute('data-text');
      if (promptText) {
        handleSend(promptText);
      }
    });
  });
});
