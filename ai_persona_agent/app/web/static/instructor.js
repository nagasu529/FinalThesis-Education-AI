// Interactive Instructor Dashboard Client
document.addEventListener('DOMContentLoaded', () => {
  const btnEmergencyStop = document.getElementById('btn-emergency-stop');
  const btnOpenActivity = document.getElementById('btn-open-activity');
  const sessionsTableBody = document.getElementById('sessions-table-body');

  function getInstructorKey() {
    let key = localStorage.getItem('instructor_secret_key');
    if (!key) {
      key = prompt('กรุณากรอกรหัสผ่านผู้สอน (Instructor Secret Key):', 'default_local_secret_for_development');
      if (key) {
        localStorage.setItem('instructor_secret_key', key);
      }
    }
    return key || 'default_local_secret_for_development';
  }

  async function fetchSessions() {
    const key = getInstructorKey();
    try {
      const res = await fetch('/api/instructor/sessions', {
        headers: { 'X-Instructor-Key': key }
      });

      if (!res.ok) {
        if (res.status === 401) {
          localStorage.removeItem('instructor_secret_key');
          alert('รหัสผ่านผู้สอนไม่ถูกต้อง กรุณากรอกใหม่');
        }
        return;
      }

      const sessions = await res.json();
      if (!sessionsTableBody) return;

      if (sessions.length === 0) {
        sessionsTableBody.innerHTML = '<tr><td colspan="6" style="padding: 24px; text-align: center; color: var(--text-muted);">ยังไม่มีเซสชันที่เชื่อมต่อในขณะนี้</td></tr>';
        return;
      }

      sessionsTableBody.innerHTML = sessions.map(s => `
        <tr style="border-bottom: 1px solid rgba(255,255,255,0.05);">
          <td style="padding: 12px 10px; font-weight: 600;">${s.student_pseudonym}</td>
          <td style="padding: 12px 10px;">${s.case_id}</td>
          <td style="padding: 12px 10px;"><span style="background: rgba(99,102,241,0.15); color: #a5b4fc; padding: 4px 8px; border-radius: 4px;">${s.assigned_persona}</span></td>
          <td style="padding: 12px 10px;">${s.activity_mode}</td>
          <td style="padding: 12px 10px; color: ${s.is_active ? 'var(--success)' : 'var(--danger)'};">${s.is_active ? 'Active' : 'Closed'}</td>
          <td style="padding: 12px 10px; color: var(--text-muted); font-size: 12px;">${s.created_at ? s.created_at.split('T')[1].split('.')[0] : '-'}</td>
        </tr>
      `).join('');
    } catch (err) {
      console.error('Error fetching sessions:', err);
    }
  }

  if (btnEmergencyStop) {
    btnEmergencyStop.addEventListener('click', async () => {
      if (!confirm('⚠️ คำเตือน: คุณต้องการสั่ง "หยุดทุกเซสชันฉุกเฉิน (Stop All)" ใช่หรือไม่?\n\nเซสชันทั้งหมดจะถูกปิดทันทีและผู้เรียนจะไม่สามารถส่งข้อความได้')) {
        return;
      }

      const key = getInstructorKey();
      try {
        const res = await fetch('/api/instructor/activity/stop', {
          method: 'POST',
          headers: { 'X-Instructor-Key': key }
        });

        if (!res.ok) {
          alert('ไม่สามารถสั่งหยุดฉุกเฉินได้ ตรวจสอบสิทธิ์ผู้สอน');
          return;
        }

        const data = await res.json();
        alert(`สั่งหยุดฉุกเฉินสำเร็จ! ปิดเซสชันไปแล้วทั้งหมด ${data.stopped_count} เซสชัน`);
        fetchSessions();
      } catch (err) {
        alert('เกิดข้อผิดพลาด: ' + err.message);
      }
    });
  }

  if (btnOpenActivity) {
    btnOpenActivity.addEventListener('click', async () => {
      const caseId = prompt('ระบุรหัสกรณีปัญหา (no_display_ram, dhcp_ip, dns_gateway):', 'no_display_ram');
      if (!caseId) return;

      const mode = prompt('ระบุโหมดกิจกรรม (learning, baseline, post, transfer):', 'learning');
      if (!mode) return;

      const key = getInstructorKey();
      try {
        const res = await fetch('/api/instructor/activity/open', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'X-Instructor-Key': key
          },
          body: JSON.stringify({ case_id: caseId.trim(), activity_mode: mode.trim() })
        });

        if (!res.ok) {
          alert('ไม่สามารถเปิดกิจกรรมได้');
          return;
        }

        const data = await res.json();
        alert(`เปิดกิจกรรมสำเร็จ!\n- กรณีปัญหา: ${data.case_id}\n- โหมด: ${data.activity_mode}\n- สถานะ: ${data.status}`);
        fetchSessions();
      } catch (err) {
        alert('เกิดข้อผิดพลาด: ' + err.message);
      }
    });
  }

  // Initial fetch and polling every 5s
  fetchSessions();
  setInterval(fetchSessions, 5000);
});
