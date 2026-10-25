// Interactive chat client for student session
document.addEventListener('DOMContentLoaded', () => {
  const chatInput = document.getElementById('chat-input');
  const sendBtn = document.getElementById('send-btn');
  const chatHistory = document.getElementById('chat-history');

  function appendMessage(text, role, isWarning = false) {
    const bubble = document.createElement('div');
    bubble.className = `chat-bubble ${isWarning ? 'bubble-warning' : (role === 'student' ? 'bubble-student' : 'bubble-assistant')}`;
    bubble.innerText = text;
    chatHistory.appendChild(bubble);
    chatHistory.scrollTop = chatHistory.scrollHeight;
  }

  async function handleSend() {
    const text = chatInput.value.trim();
    if (!text) return;

    if (!currentSessionId) {
      appendMessage('ยังไม่ได้เริ่มต้นเซสชัน กรุณารีเฟรชหรือติดต่อผู้สอน', 'assistant', true);
      return;
    }

    if (!aiAllowed) {
      appendMessage('ไม่อนุญาตให้ใช้ AI ในโหมดการประเมินนี้ตามระเบียบวิธีวิจัย', 'assistant', true);
      return;
    }

    appendMessage(text, 'student');
    chatInput.value = '';
    sendBtn.disabled = true;

    try {
      const res = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          session_id: currentSessionId,
          message: text,
        }),
      });

      if (!res.ok) {
        const err = await res.json();
        appendMessage(`[แจ้งเตือน] ${err.detail || 'เกิดข้อผิดพลาดในการเชื่อมต่อ'}`, 'assistant', true);
        return;
      }

      const data = await res.json();
      appendMessage(data.visible_reply, 'assistant', !data.is_safe);
    } catch (err) {
      appendMessage(`เกิดข้อผิดพลาดในการส่งข้อมูล: ${err.message}`, 'assistant', true);
    } finally {
      sendBtn.disabled = false;
      chatInput.focus();
    }
  }

  sendBtn.addEventListener('click', handleSend);
  chatInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') handleSend();
  });
});
