const API_BASE = "http://localhost:8000/api";

// Direct Booking Handling
document.getElementById('booking-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const payload = {
        patient_name: document.getElementById('patient-name').value,
        phone: document.getElementById('phone').value,
        department: document.getElementById('department').value,
        preferred_time: document.getElementById('slot-time').value
    };

    try {
        const res = await fetch(`${API_BASE}/queue/book`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(payload)
        });
        const data = await res.json();
        
        if (data.status === 'success') {
            const ticket = data.ticket;
            document.getElementById('res-token').innerText = ticket.token_code;
            document.getElementById('res-id').innerText = ticket.ticket_id;
            document.getElementById('res-wait').innerText = ticket.estimated_wait_mins;
            document.getElementById('ticket-result').classList.remove('hidden');
        }
    } catch (err) {
        // Fallback for demo without backend
        document.getElementById('res-token').innerText = "A-013";
        document.getElementById('res-id').innerText = "TICK-" + Math.floor(1000 + Math.random() * 9000);
        document.getElementById('res-wait').innerText = "10";
        document.getElementById('ticket-result').classList.remove('hidden');
    }
});

// Chat Assistant Handling
document.getElementById('chat-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const inputField = document.getElementById('user-input');
    const message = inputField.value.trim();
    const lang = document.getElementById('lang-select').value;
    
    if (!message) return;

    appendMessage('User', message, 'user-msg');
    inputField.value = '';

    try {
        const res = await fetch(`${API_BASE}/chat`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ user_id: "demo_user", language: lang, message: message })
        });
        const data = await res.json();
        appendMessage('AuraBot', `${data.response.answer}

${data.response.disclaimer}`, 'bot-msg');
    } catch (err) {
        // Simple fallback response
        appendMessage('AuraBot', `[Demo Mode] For maternal health, vaccination, or bypassing lines, please check options above. (Language: ${lang})`, 'bot-msg');
    }
});

function appendMessage(sender, text, className) {
    const chatWin = document.getElementById('chat-window');
    const msgDiv = document.createElement('div');
    msgDiv.className = `chat-msg ${className}`;
    msgDiv.innerHTML = `<strong>${sender}:</strong> ${text.replace(/
/g, '<br>')}`;
    chatWin.appendChild(msgDiv);
    chatWin.scrollTop = chatWin.scrollHeight;
}
