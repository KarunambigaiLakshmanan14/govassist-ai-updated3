CHATBOT_UI_HTML = '''
<button type="button" class="ai-chat-fab" id="aiSchemeFab" aria-label="Open AI Scheme Assistant">
    <span>AI Scheme Assistant</span>
</button>

<div class="ai-chat-panel" id="aiSchemePanel" role="dialog" aria-label="AI Scheme Assistant Chat">
    <div class="ai-chat-header">
        <div>
            <div class="ai-chat-title">AI Scheme Assistant</div>
            <div class="ai-chat-sub">Tamil • English • Tanglish • Scheme Specific</div>
        </div>
        <button type="button" class="ai-chat-close" id="aiSchemeClose" aria-label="Close chat">✕</button>
    </div>
    <div class="ai-chat-messages" id="aiSchemeMessages">
        <div class="ai-msg bot">Ask about a scheme name, eligibility, age/income limits, documents, or how to apply.</div>
    </div>
    <form class="ai-chat-form" id="aiSchemeForm">
        <input type="text" class="ai-chat-input" id="aiSchemeInput" placeholder="Ask about a scheme..." autocomplete="off" required>
        <button type="submit" class="ai-chat-send" id="aiSchemeSend">Send</button>
    </form>
</div>
'''

CHATBOT_UI_SCRIPT = '''
<script>
(function() {
    var fab = document.getElementById('aiSchemeFab');
    var panel = document.getElementById('aiSchemePanel');
    var closeBtn = document.getElementById('aiSchemeClose');
    var form = document.getElementById('aiSchemeForm');
    var input = document.getElementById('aiSchemeInput');
    var messages = document.getElementById('aiSchemeMessages');
    var sendBtn = document.getElementById('aiSchemeSend');

    if (!fab || !panel || !form || !input || !messages) return;

    function setOpen(open) {
        panel.classList.toggle('open', open);
        if (open) {
            setTimeout(function() { input.focus(); }, 60);
        }
    }

    fab.addEventListener('click', function(e) {
        e.preventDefault();
        setOpen(!panel.classList.contains('open'));
    });

    if (closeBtn) {
        closeBtn.addEventListener('click', function(e) {
            e.preventDefault();
            setOpen(false);
        });
    }

    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' && panel.classList.contains('open')) {
            setOpen(false);
        }
    });

    function addBubble(text, sender) {
        var el = document.createElement('div');
        el.className = 'ai-msg ' + sender;
        el.textContent = text;
        messages.appendChild(el);
        messages.scrollTop = messages.scrollHeight;
        return el;
    }

    form.addEventListener('submit', function(e) {
        e.preventDefault();
        var msg = (input.value || '').trim();
        if (!msg) return;

        addBubble(msg, 'user');
        input.value = '';
        if (sendBtn) sendBtn.disabled = true;
        var botBubble = addBubble('...', 'bot');

        fetch('/api/chat', {
            method: 'POST',
            credentials: 'same-origin',
            headers: {
                'Content-Type': 'application/json',
                'Accept': 'application/json'
            },
            body: JSON.stringify({ message: msg })
        })
        .then(function(res) {
            var contentType = res.headers.get('content-type') || '';
            if (contentType.toLowerCase().indexOf('application/json') === -1) {
                return res.text().then(function(rawText) {
                    var snippet = (rawText || '').replace(/\s+/g, ' ').trim().slice(0, 140);
                    throw new Error('Non-JSON response (HTTP ' + res.status + '): ' + (snippet || 'Empty body'));
                });
            }
            return res.json().then(function(data) {
                if (!res.ok) {
                    var serverErr = (data && (data.error || data.message)) || ('HTTP ' + res.status);
                    throw new Error(serverErr + ' (HTTP ' + res.status + ')');
                }
                return data;
            });
        })
        .then(function(data) {
            var reply = (data && (data.reply || data.response || data.answer || data.message)) || '';
            botBubble.textContent = String(reply).trim() || 'Empty reply returned from /api/chat.';
            if (sendBtn) sendBtn.disabled = false;
        })
        .catch(function(err) {
            var detail = (err && err.message) ? err.message : String(err);
            botBubble.textContent = 'Chat request failed: ' + detail;
            if (sendBtn) sendBtn.disabled = false;
        });
    });
})();
</script>
'''


def render_chatbot_widget() -> str:
    return CHATBOT_UI_HTML + CHATBOT_UI_SCRIPT