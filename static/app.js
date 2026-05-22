document.addEventListener('DOMContentLoaded', () => {
    const callBtn = document.getElementById('call_btn');
    const phoneInput = document.getElementById('phone_number');
    const statusMsg = document.getElementById('status_msg');
    const btnText = document.querySelector('.btn-text');
    const spinner = document.querySelector('.spinner');
    const overlay = document.getElementById('connecting_overlay');
    const closeOverlayBtn = document.getElementById('close_overlay_btn');
    const logsContainer = document.getElementById('logs_container');
    const livePulse = document.getElementById('live_pulse');

    let logPollInterval = null;
    let lastLogCount = 0;

    callBtn.addEventListener('click', async () => {
        const phone = phoneInput.value.trim();
        if (!phone) {
            showStatus('Please enter a phone number.', 'error');
            return;
        }

        // UI Loading state
        callBtn.disabled = true;
        btnText.classList.add('hidden');
        spinner.classList.remove('hidden');
        showStatus('Initiating call...', '');

        try {
            const response = await fetch('/trigger_call', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ phone_number: phone })
            });

            const result = await response.json();

            if (response.ok) {
                showStatus(`Call initiated successfully! (${result.mode} mode)`, 'success');
                showOverlay();
                startLogPolling();
            } else {
                showStatus(`Error: ${result.error}`, 'error');
            }
        } catch (error) {
            showStatus(`Failed to connect to server: ${error.message}`, 'error');
        } finally {
            callBtn.disabled = false;
            btnText.classList.remove('hidden');
            spinner.classList.add('hidden');
        }
    });

    closeOverlayBtn.addEventListener('click', () => {
        overlay.classList.add('hidden');
    });

    function showStatus(msg, type) {
        statusMsg.textContent = msg;
        statusMsg.className = 'status-msg'; // reset
        if (type === 'error') statusMsg.classList.add('status-error');
        if (type === 'success') statusMsg.classList.add('status-success');
    }

    function showOverlay() {
        overlay.classList.remove('hidden');
    }

    function startLogPolling() {
        if (logPollInterval) clearInterval(logPollInterval);
        livePulse.classList.remove('hidden');
        lastLogCount = 0;
        logsContainer.innerHTML = ''; // clear previous
        
        logPollInterval = setInterval(fetchLogs, 1000);
        
        // Stop polling after 2 minutes to prevent infinite requests
        setTimeout(() => {
            clearInterval(logPollInterval);
            livePulse.classList.add('hidden');
        }, 120000);
    }

    async function fetchLogs() {
        try {
            const response = await fetch('/logs');
            const data = await response.json();
            
            if (data.logs.length > lastLogCount) {
                // New logs found
                if (lastLogCount === 0) {
                    logsContainer.innerHTML = ''; // remove empty state
                }
                
                for (let i = lastLogCount; i < data.logs.length; i++) {
                    const log = data.logs[i];
                    addLogEntry(log);
                }
                lastLogCount = data.logs.length;
                
                // Auto scroll to bottom
                logsContainer.scrollTop = logsContainer.scrollHeight;
            }
        } catch (error) {
            console.error('Error fetching logs:', error);
        }
    }

    function addLogEntry(log) {
        const div = document.createElement('div');
        div.classList.add('log-entry');
        
        if (log.role === 'system') {
            div.classList.add('log-system');
        } else if (log.role === 'ai') {
            div.classList.add('log-ai');
            div.innerHTML = `<strong>AI:</strong> ${log.message}`;
        } else if (log.role === 'user') {
            div.classList.add('log-user');
            div.innerHTML = `<strong>User:</strong> ${log.message}`;
        }
        
        if (log.role === 'system') {
            div.textContent = log.message;
        }

        logsContainer.appendChild(div);
    }
});
