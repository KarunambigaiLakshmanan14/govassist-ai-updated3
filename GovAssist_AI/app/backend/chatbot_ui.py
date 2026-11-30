CHATBOT_STYLES = '''
/* GovAssist AI Citizen Chatbot Widget */
.ga-chat-launcher {
    position: fixed;
    right: 24px;
    bottom: 24px;
    z-index: 120;
    display: inline-flex;
    align-items: center;
    gap: 10px;
    padding: 12px 18px;
    border-radius: 999px;
    border: 1px solid rgba(255, 255, 255, 0.22);
    background: linear-gradient(135deg, #0b1120 0%, #1e3a8a 60%, #2563eb 100%);
    color: #ffffff;
    font-family: inherit;
    font-size: 0.86rem;
    font-weight: 700;
    cursor: pointer;
    box-shadow: 0 12px 28px rgba(15, 23, 42, 0.28), 0 4px 10px rgba(37, 99, 235, 0.25);
    transition: transform 0.18s ease, box-shadow 0.18s ease;
}

.ga-chat-launcher:hover {
    transform: translateY(-2px);
    box-shadow: 0 16px 34px rgba(15, 23, 42, 0.34), 0 6px 14px rgba(37, 99, 235, 0.32);
}

.ga-chat-launcher-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: #22c55e;
    box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.28);
    flex-shrink: 0;
}

.ga-chat-window {
    position: fixed;
    right: 24px;
    bottom: 86px;
    width: 400px;
    max-width: calc(100vw - 32px);
    height: 570px;
    max-height: calc(100vh - 110px);
    background: #ffffff;
    border: 1px solid var(--border-color, #e2e8f0);
    border-radius: 20px;
    box-shadow: 0 24px 60px rgba(15, 23, 42, 0.22), 0 6px 20px rgba(15, 23, 42, 0.08);
    z-index: 125;
    display: none;
    flex-direction: column;
    overflow: hidden;
}

.ga-chat-window.open {
    display: flex;
    animation: gaChatSlideUp 0.2s ease-out;
}

@keyframes gaChatSlideUp {
    from { opacity: 0; transform: translateY(12px) scale(0.98); }
    to { opacity: 1; transform: translateY(0) scale(1); }
}

.ga-chat-tricolor {
    height: 3px;
    background: linear-gradient(90deg, #ff6b00 0%, #ffffff 50%, #16a34a 100%);
    flex-shrink: 0;
}

.ga-chat-header {
    background: linear-gradient(135deg, #0b1120 0%, #1e293b 100%);
    color: #ffffff;
    padding: 13px 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-shrink: 0;
}

.ga-chat-header-left {
    display: flex;
    align-items: center;
    gap: 10px;
    min-width: 0;
}

.ga-chat-avatar {
    width: 34px;
    height: 34px;
    border-radius: 10px;
    background: linear-gradient(135deg, #2563eb 0%, #4f46e5 100%);
    display: grid;
    place-items: center;
    color: #ffffff;
    flex-shrink: 0;
}

.ga-chat-title {
    font-size: 0.92rem;
    font-weight: 800;
    line-height: 1.2;
    color: #ffffff;
}

.ga-chat-subtitle {
    font-size: 0.7rem;
    color: #93c5fd;
    font-weight: 600;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.ga-chat-controls {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-shrink: 0;
}

.ga-lang-select {
    width: auto !important;
    padding: 4px 8px !important;
    font-size: 0.72rem !important;
    font-weight: 700;
    border-radius: 8px !important;
    border: 1px solid rgba(255, 255, 255, 0.22) !important;
    background: rgba(255, 255, 255, 0.1) !important;
    color: #ffffff !important;
    cursor: pointer;
}

.ga-lang-select option {
    color: #0f172a;
    background: #ffffff;
}

.ga-chat-icon-btn {
    width: 30px;
    height: 30px;
    border-radius: 8px;
    border: 1px solid rgba(255, 255, 255, 0.18);
    background: rgba(255, 255, 255, 0.08);
    color: #e2e8f0;
    display: grid;
    place-items: center;
    cursor: pointer;
    transition: background 0.15s ease, color 0.15s ease;
    font-family: inherit;
    font-size: 0.9rem;
}

.ga-chat-icon-btn:hover {
    background: rgba(255, 255, 255, 0.18);
    color: #ffffff;
}

.ga-chat-messages {
    flex: 1;
    overflow-y: auto;
    padding: 14px;
    background: #f8fafc;
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.ga-msg-row {
    display: flex;
    flex-direction: column;
    max-width: 88%;
}

.ga-msg-row.user {
    align-self: flex-end;
    align-items: flex-end;
}

.ga-msg-row.assistant {
    align-self: flex-start;
    align-items: flex-start;
}

.ga-msg-bubble {
    padding: 10px 13px;
    border-radius: 14px;
    font-size: 0.83rem;
    line-height: 1.5;
    white-space: pre-wrap;
    word-break: break-word;
}

.ga-msg-row.user .ga-msg-bubble {
    background: #2563eb;
    color: #ffffff;
    border-bottom-right-radius: 4px;
    box-shadow: 0 2px 8px rgba(37, 99, 235, 0.22);
}

.ga-msg-row.assistant .ga-msg-bubble {
    background: #ffffff;
    color: #0f172a;
    border: 1px solid #e2e8f0;
    border-bottom-left-radius: 4px;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.05);
}

.ga-msg-meta {
    font-size: 0.67rem;
    color: #64748b;
    margin-top: 4px;
    padding: 0 4px;
    display: flex;
    align-items: center;
    gap: 6px;
}

.ga-notice-pill {
    margin-top: 6px;
    padding: 6px 10px;
    border-radius: 9px;
    background: #fffbeb;
    border: 1px solid #fde68a;
    color: #92400e;
    font-size: 0.71rem;
    font-weight: 600;
    line-height: 1.35;
}

.ga-scheme-cards {
    margin-top: 8px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    width: 100%;
}

.ga-scheme-mini {
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
    padding: 8px 10px;
    font-size: 0.76rem;
}

.ga-scheme-mini-title {
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 2px;
}

.ga-scheme-mini-meta {
    color: #475569;
    font-size: 0.72rem;
    margin-bottom: 4px;
}

.ga-scheme-mini-link {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    color: #2563eb;
    font-weight: 700;
    font-size: 0.72rem;
    text-decoration: none;
}

.ga-scheme-mini-link:hover {
    text-decoration: underline;
}

.ga-suggestions {
    padding: 8px 14px 4px;
    background: #f8fafc;
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    border-top: 1px solid #f1f5f9;
}

.ga-suggestion-chip {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    color: #1e293b;
    border-radius: 999px;
    padding: 5px 10px;
    font-size: 0.73rem;
    font-weight: 600;
    font-family: inherit;
    cursor: pointer;
    transition: all 0.15s ease;
    text-align: left;
}

.ga-suggestion-chip:hover {
    border-color: #2563eb;
    color: #2563eb;
    background: #eff6ff;
}

.ga-typing {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 10px 14px;
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    border-bottom-left-radius: 4px;
    align-self: flex-start;
}

.ga-typing span {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #64748b;
    animation: gaBounce 1.2s infinite ease-in-out;
}

.ga-typing span:nth-child(2) { animation-delay: 0.18s; }
.ga-typing span:nth-child(3) { animation-delay: 0.36s; }

@keyframes gaBounce {
    0%, 80%, 100% { transform: scale(0.75); opacity: 0.45; }
    40% { transform: scale(1.1); opacity: 1; }
}

.ga-chat-error {
    margin: 0 14px 8px;
    padding: 7px 10px;
    border-radius: 9px;
    background: #fef2f2;
    border: 1px solid #fecaca;
    color: #dc2626;
    font-size: 0.75rem;
    font-weight: 600;
    display: none;
}

.ga-chat-input-bar {
    padding: 10px 12px;
    background: #ffffff;
    border-top: 1px solid #e2e8f0;
    display: flex;
    align-items: flex-end;
    gap: 8px;
    flex-shrink: 0;
}

.ga-chat-input {
    flex: 1;
    resize: none;
    min-height: 40px;
    max-height: 96px;
    padding: 9px 12px !important;
    border-radius: 11px !important;
    border: 1px solid #cbd5e1 !important;
    font-size: 0.84rem !important;
    line-height: 1.4;
    font-family: inherit;
}

.ga-chat-send-btn {
    height: 40px;
    padding: 0 14px;
    border-radius: 11px;
    border: none;
    background: linear-gradient(135deg, #ea580c, #f97316);
    color: #ffffff;
    font-weight: 700;
    font-size: 0.82rem;
    font-family: inherit;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 5px;
    flex-shrink: 0;
    transition: filter 0.15s ease;
}

.ga-chat-send-btn:hover:not(:disabled) {
    filter: brightness(1.05);
}

.ga-chat-send-btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}

@media (max-width: 560px) {
    .ga-chat-launcher {
        right: 16px;
        bottom: 16px;
        padding: 12px 15px;
    }
    .ga-chat-window {
        right: 10px;
        left: 10px;
        bottom: 74px;
        width: auto;
        max-width: none;
        height: 74vh;
        max-height: calc(100vh - 92px);
    }
}
'''

CHATBOT_HTML = '''
<button type="button" class="ga-chat-launcher" id="gaChatLauncher" aria-label="Open GovAssist AI Assistant" aria-expanded="false">
    <span class="ga-chat-launcher-dot"></span>
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
    <span>AI Scheme Assistant</span>
</button>

<section class="ga-chat-window" id="gaChatWindow" role="dialog" aria-label="GovAssist AI Scheme Assistant">
    <div class="ga-chat-tricolor"></div>
    <header class="ga-chat-header">
        <div class="ga-chat-header-left">
            <div class="ga-chat-avatar" aria-hidden="true">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2a4 4 0 0 1 4 4v2h2a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2V6a4 4 0 0 1 4-4z"/><circle cx="9" cy="13" r="1"/><circle cx="15" cy="13" r="1"/></svg>
            </div>
            <div style="min-width:0;">
                <div class="ga-chat-title">GovAssist AI Assistant</div>
                <div class="ga-chat-subtitle">Verified Scheme &amp; Eligibility Guide</div>
            </div>
        </div>
        <div class="ga-chat-controls">
            <select id="gaChatLang" class="ga-lang-select" aria-label="Chat language">
                <option value="auto">Auto</option>
                <option value="en">EN</option>
                <option value="ta">தமிழ்</option>
            </select>
            <button type="button" class="ga-chat-icon-btn" id="gaChatClearBtn" title="Clear conversation" aria-label="Clear conversation">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="3 6 5 6 21 6"/><path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/><path d="M10 11v6"/><path d="M14 11v6"/></svg>
            </button>
            <button type="button" class="ga-chat-icon-btn" id="gaChatCloseBtn" title="Close chat" aria-label="Close chat">✕</button>
        </div>
    </header>

    <div class="ga-chat-messages" id="gaChatMessages" aria-live="polite"></div>

    <div class="ga-suggestions" id="gaChatSuggestions">
        <button type="button" class="ga-suggestion-chip" data-ga-prompt="What government schemes are available for farmers?">Schemes for farmers</button>
        <button type="button" class="ga-suggestion-chip" data-ga-prompt="Which schemes are available for students?">Schemes for students</button>
        <button type="button" class="ga-suggestion-chip" data-ga-prompt="What schemes are available for women?">Schemes for women</button>
        <button type="button" class="ga-suggestion-chip" data-ga-prompt="Are there any schemes for low-income families?">Low-income families</button>
        <button type="button" class="ga-suggestion-chip" data-ga-prompt="விவசாயிகளுக்கான அரசு திட்டங்கள் என்ன?">தமிழில் கேளுங்கள்</button>
    </div>

    <div class="ga-chat-error" id="gaChatError"></div>

    <form class="ga-chat-input-bar" id="gaChatForm">
        <textarea id="gaChatInput" class="ga-chat-input" rows="1" maxlength="1000" placeholder="Ask in English or தமிழ் about schemes, documents, eligibility..."></textarea>
        <button type="submit" class="ga-chat-send-btn" id="gaChatSendBtn">Send</button>
    </form>
</section>
'''

CHATBOT_SCRIPTS = '''
<script>
(function() {
    var launcher = document.getElementById('gaChatLauncher');
    var win = document.getElementById('gaChatWindow');
    var closeBtn = document.getElementById('gaChatCloseBtn');
    var clearBtn = document.getElementById('gaChatClearBtn');
    var messagesEl = document.getElementById('gaChatMessages');
    var suggestionsEl = document.getElementById('gaChatSuggestions');
    var form = document.getElementById('gaChatForm');
    var input = document.getElementById('gaChatInput');
    var sendBtn = document.getElementById('gaChatSendBtn');
    var langSelect = document.getElementById('gaChatLang');
    var errorEl = document.getElementById('gaChatError');

    if (!launcher || !win || !messagesEl || !form || !input) return;

    var isSending = false;
    var historyLoaded = false;
    var cachedUserName = '';
    var cachedHasProfile = false;

    function showError(msg) {
        if (!errorEl) return;
        if (!msg) {
            errorEl.style.display = 'none';
            errorEl.textContent = '';
            return;
        }
        errorEl.textContent = msg;
        errorEl.style.display = 'block';
    }

    function scrollToBottom() {
        messagesEl.scrollTop = messagesEl.scrollHeight;
    }

    function appendWelcomeMessage(userName, hasProfile) {
        var row = document.createElement('div');
        row.className = 'ga-msg-row assistant';

        var bubble = document.createElement('div');
        bubble.className = 'ga-msg-bubble';
        var greetingName = userName ? (' ' + userName) : '';
        var profileNote = hasProfile
            ? '\n\nI can also use your latest Citizen Portal eligibility profile to explain which schemes match or what rules are unmet.'
            : '\n\nTip: Share your age, gender, state, occupation, and income — or submit the Eligibility Finder — for personalized recommendations.';
        bubble.textContent =
            'Hello' + greetingName + '! Welcome to GovAssist AI — Empowering Every Indian with AI-Guided Welfare.\n\n' +
            'Ask me in English or தமிழ் about:\n' +
            '• Central & Tamil Nadu welfare schemes\n' +
            '• Why you qualify or what criteria are missing\n' +
            '• Required documents & official application portals' +
            profileNote;

        var meta = document.createElement('div');
        meta.className = 'ga-msg-meta';
        meta.textContent = 'GovAssist AI • Verified Scheme Database';

        row.appendChild(bubble);
        row.appendChild(meta);
        messagesEl.appendChild(row);
    }

    function renderMessage(entry) {
        var row = document.createElement('div');
        row.className = 'ga-msg-row ' + (entry.role === 'user' ? 'user' : 'assistant');

        var bubble = document.createElement('div');
        bubble.className = 'ga-msg-bubble';
        bubble.textContent = entry.content || '';
        row.appendChild(bubble);

        if (entry.role !== 'user' && entry.notice) {
            var notice = document.createElement('div');
            notice.className = 'ga-notice-pill';
            notice.textContent = entry.notice;
            row.appendChild(notice);
        }

        if (entry.role !== 'user' && Array.isArray(entry.schemes) && entry.schemes.length > 0) {
            var cardsWrap = document.createElement('div');
            cardsWrap.className = 'ga-scheme-cards';
            entry.schemes.slice(0, 3).forEach(function(sc) {
                var card = document.createElement('div');
                card.className = 'ga-scheme-mini';

                var title = document.createElement('div');
                title.className = 'ga-scheme-mini-title';
                title.textContent = sc.name_en || '';
                card.appendChild(title);

                var metaTxt = document.createElement('div');
                metaTxt.className = 'ga-scheme-mini-meta';
                metaTxt.textContent = (sc.level || '') + ' • ' + (sc.benefit || '');
                card.appendChild(metaTxt);

                if (sc.official_url) {
                    var link = document.createElement('a');
                    link.className = 'ga-scheme-mini-link';
                    link.href = sc.official_url;
                    link.target = '_blank';
                    link.rel = 'noopener noreferrer';
                    link.textContent = 'Official Portal ↗';
                    card.appendChild(link);
                }
                cardsWrap.appendChild(card);
            });
            row.appendChild(cardsWrap);
        }

        var meta = document.createElement('div');
        meta.className = 'ga-msg-meta';
        var modeLabel = entry.role === 'user'
            ? 'You'
            : (entry.mode === 'gemini' ? 'GovAssist AI (Gemini)' : 'GovAssist AI (Verified DB)');
        meta.textContent = entry.time ? (modeLabel + ' • ' + entry.time) : modeLabel;
        row.appendChild(meta);

        messagesEl.appendChild(row);
    }

    function renderHistory(messages, userName, hasProfile) {
        messagesEl.innerHTML = '';
        appendWelcomeMessage(userName, hasProfile);
        if (Array.isArray(messages) && messages.length > 0) {
            messages.forEach(renderMessage);
            if (suggestionsEl) suggestionsEl.style.display = 'none';
        } else if (suggestionsEl) {
            suggestionsEl.style.display = 'flex';
        }
        scrollToBottom();
    }

    function loadHistory() {
        fetch('/api/chatbot/history', { credentials: 'same-origin' })
            .then(function(res) {
                if (!res.ok) throw new Error('Unable to load chat history');
                return res.json();
            })
            .then(function(data) {
                historyLoaded = true;
                cachedUserName = data.user_name || '';
                cachedHasProfile = Boolean(data.has_profile);
                renderHistory(data.messages || [], cachedUserName, cachedHasProfile);
            })
            .catch(function() {
                if (!historyLoaded) {
                    renderHistory([], '', false);
                }
            });
    }

    function openChat() {
        win.classList.add('open');
        launcher.setAttribute('aria-expanded', 'true');
        try { sessionStorage.setItem('ga_chat_open', '1'); } catch (e) {}
        if (!historyLoaded) loadHistory();
        setTimeout(function() { input.focus(); }, 60);
    }

    function closeChat() {
        win.classList.remove('open');
        launcher.setAttribute('aria-expanded', 'false');
        try { sessionStorage.setItem('ga_chat_open', '0'); } catch (e) {}
    }

    function showTypingIndicator() {
        var typing = document.createElement('div');
        typing.className = 'ga-typing';
        typing.id = 'gaTypingIndicator';
        typing.innerHTML = '<span></span><span></span><span></span>';
        messagesEl.appendChild(typing);
        scrollToBottom();
    }

    function removeTypingIndicator() {
        var existing = document.getElementById('gaTypingIndicator');
        if (existing && existing.parentNode) existing.parentNode.removeChild(existing);
    }

    function sendMessage(text) {
        if (isSending) return;
        var clean = (text || '').trim();
        if (!clean) {
            showError('Please enter a message before sending.');
            return;
        }

        showError('');
        isSending = true;
        sendBtn.disabled = true;
        if (suggestionsEl) suggestionsEl.style.display = 'none';

        var now = new Date();
        var hhmm = String(now.getHours()).padStart(2, '0') + ':' + String(now.getMinutes()).padStart(2, '0');
        renderMessage({ role: 'user', content: clean, time: hhmm });
        input.value = '';
        input.style.height = 'auto';
        showTypingIndicator();

        fetch('/api/chatbot/message', {
            method: 'POST',
            credentials: 'same-origin',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                message: clean,
                language: langSelect ? langSelect.value : 'auto'
            })
        })
        .then(function(res) {
            return res.json().then(function(data) {
                return { ok: res.ok, status: res.status, data: data };
            });
        })
        .then(function(resp) {
            removeTypingIndicator();
            if (!resp.ok || !resp.data || resp.data.status !== 'ok') {
                var errMsg = (resp.data && resp.data.error) ? resp.data.error : 'Unable to get a response right now. Please try again.';
                showError(errMsg);
                return;
            }
            renderMessage({
                role: 'assistant',
                content: resp.data.reply,
                mode: resp.data.mode,
                notice: resp.data.notice,
                schemes: resp.data.schemes || [],
                time: hhmm
            });
            scrollToBottom();
        })
        .catch(function() {
            removeTypingIndicator();
            showError('Network error while contacting GovAssist AI. Please check your connection and try again.');
        })
        .finally(function() {
            isSending = false;
            sendBtn.disabled = false;
            input.focus();
        });
    }

    launcher.addEventListener('click', function() {
        if (win.classList.contains('open')) closeChat();
        else openChat();
    });

    if (closeBtn) closeBtn.addEventListener('click', closeChat);

    if (clearBtn) {
        clearBtn.addEventListener('click', function() {
            showError('');
            fetch('/api/chatbot/clear', { method: 'POST', credentials: 'same-origin' })
                .then(function() {
                    renderHistory([], cachedUserName, cachedHasProfile);
                })
                .catch(function() {
                    showError('Unable to clear chat right now.');
                });
        });
    }

    if (suggestionsEl) {
        suggestionsEl.querySelectorAll('[data-ga-prompt]').forEach(function(btn) {
            btn.addEventListener('click', function() {
                var prompt = btn.getAttribute('data-ga-prompt');
                if (prompt) sendMessage(prompt);
            });
        });
    }

    form.addEventListener('submit', function(e) {
        e.preventDefault();
        sendMessage(input.value);
    });

    input.addEventListener('keydown', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage(input.value);
        }
    });

    input.addEventListener('input', function() {
        input.style.height = 'auto';
        input.style.height = Math.min(input.scrollHeight, 96) + 'px';
    });

    try {
        if (sessionStorage.getItem('ga_chat_open') === '1') {
            openChat();
        }
    } catch (e) {}
})();
</script>
'''
