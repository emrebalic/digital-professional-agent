"""Styling constants for Emre Baliç's Digital Twin."""

EXAMPLES = [
    "Tell me about your background and experience.",
    "What are your strongest technical skills?",
    "What are you currently learning or working on?",
    "How can I get in touch with you?",
]


HEADER_HTML = """
<div class="twin-hero">

    <div class="twin-symbol">
        <div class="twin-circle twin-circle-left"></div>
        <div class="twin-circle twin-circle-right"></div>

        <div class="twin-spark">
            ✦
        </div>
    </div>

    <h1>Emre Baliç's Digital Twin</h1>

    <p class="twin-subtitle">
        Talk to my AI twin about my career
    </p>

    <div class="social-links">

        <a
            href="https://github.com/emrebalic"
            target="_blank"
            rel="noopener noreferrer"
        >
            <span class="social-icon">GH</span>
            GitHub
        </a>

        <a
            href="https://www.linkedin.com/in/emre-bali%C3%A7-728464332"
            target="_blank"
            rel="noopener noreferrer"
        >
            <span class="social-icon">in</span>
            LinkedIn
        </a>

    </div>

</div>
"""


CSS = """
:root {
    --twin-bg: #08182C;
    --twin-surface: #0E223D;
    --twin-surface-2: #102B4E;

    --twin-blue: #55B7F3;
    --twin-blue-soft: #17446B;

    --twin-border: #31506F;

    --twin-text: #FFFFFF;
    --twin-muted: #BFD3E6;
}


/* ---------- Dark only ---------- */

html {
    color-scheme: dark !important;
}

html,
body,
gradio-app,
.gradio-container {
    background: var(--twin-bg) !important;
    color: var(--twin-text) !important;
}


footer,
.built-with,
.show-api,
.api-docs {
    display: none !important;
}


.gradio-container {
    width: 100% !important;
    max-width: 920px !important;

    margin: 0 auto !important;

    padding: 32px 24px 48px !important;

    font-family:
        Inter,
        -apple-system,
        BlinkMacSystemFont,
        "Segoe UI",
        sans-serif !important;
}


.gradio-container * {
    box-sizing: border-box;
    min-width: 0;
}


/* =========================================================
   HEADER
   ========================================================= */

.twin-hero {
    text-align: center;

    margin: 4px auto 28px;
}


/* ---------- Digital Twin Symbol ---------- */

.twin-symbol {
    position: relative;

    width: 82px;
    height: 70px;

    margin: 0 auto 12px;
}


.twin-circle {
    position: absolute;

    width: 52px;
    height: 52px;

    top: 8px;

    border-radius: 50%;

    border: 2px solid var(--twin-blue);

    background: rgba(85, 183, 243, 0.04);
}


.twin-circle-left {
    left: 5px;
}


.twin-circle-right {
    right: 5px;

    border-color: rgba(255, 255, 255, 0.75);
}


.twin-spark {
    position: absolute;

    left: 50%;
    top: 50%;

    transform: translate(-50%, -50%);

    width: 32px;
    height: 32px;

    display: flex;
    align-items: center;
    justify-content: center;

    border-radius: 50%;

    background: var(--twin-bg);

    color: var(--twin-blue);

    font-size: 25px;
    line-height: 1;
}


/* ---------- Header text ---------- */

.twin-hero h1 {
    margin: 8px 0 5px !important;

    padding: 0 !important;

    border: 0 !important;

    color: #FFFFFF !important;

    font-size: 32px !important;

    font-weight: 750 !important;

    letter-spacing: -0.035em !important;

    text-align: center !important;
}


.twin-subtitle {
    margin: 0 !important;

    color: var(--twin-muted) !important;

    font-size: 15px !important;

    line-height: 1.5 !important;
}


/* =========================================================
   SOCIAL LINKS
   ========================================================= */

.social-links {
    display: flex;

    justify-content: center;

    align-items: center;

    gap: 12px;

    margin-top: 17px;

    flex-wrap: wrap;
}


.social-links a {
    display: inline-flex;

    align-items: center;

    gap: 7px;

    padding: 8px 12px;

    color: #FFFFFF !important;

    background: transparent !important;

    border: 1px solid rgba(255, 255, 255, 0.78) !important;

    border-radius: 999px !important;

    text-decoration: none !important;

    font-size: 13px !important;

    font-weight: 600 !important;

    transition:
        background 0.15s ease,
        border-color 0.15s ease;
}


.social-links a:hover {
    color: #FFFFFF !important;

    border-color: var(--twin-blue) !important;

    background: rgba(85, 183, 243, 0.14) !important;
}


.social-icon {
    width: 22px;

    height: 22px;

    display: inline-grid;

    place-items: center;

    border-radius: 50%;

    border: 1px solid rgba(255, 255, 255, 0.92);

    color: #FFFFFF !important;

    background: transparent !important;

    font-size: 10px !important;

    font-weight: 800 !important;
}


/* =========================================================
   GRADIO
   ========================================================= */

.block,
.form {
    background: transparent !important;

    box-shadow: none !important;
}


/* Hide chatbot label */

.chatbot > .block-label,
.chatbot > label,
.chatbot .label-wrap,
.chatbot .block-label,
.chatbot > .label-container {
    display: none !important;
}


/* ---------- Chat frame ---------- */

.chatbot,
.chatbot.block {
    min-height: 470px !important;

    background: var(--twin-bg) !important;

    border: 1px solid var(--twin-border) !important;

    border-radius: 12px !important;

    box-shadow: none !important;
}


.chatbot .placeholder,
.chatbot .placeholder * {
    color: var(--twin-muted) !important;
}


/* =========================================================
   MESSAGE ROWS
   ========================================================= */

.message-row,
.message-row > div,
.message-row .role,
.message-wrap,
.bubble-wrap {
    background: transparent !important;

    border: 0 !important;

    box-shadow: none !important;
}


/* Always white text */

.message-row .message,
.message-row .message-bubble,
.message-row .bubble,
.message-row .message *,
.message-row .message-bubble *,
.message-row .bubble *,
.message-row .prose,
.message-row .prose * {
    color: #FFFFFF !important;
}


/* Shared bubble style */

.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
    padding: 10px 14px !important;

    border-radius: 14px !important;

    box-shadow: none !important;

    font-size: 14px !important;

    line-height: 1.55 !important;
}


.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p {
    margin: 0 0 8px !important;

    color: #FFFFFF !important;

    font-size: 14px !important;

    line-height: 1.55 !important;
}


.message-row .message p:last-child,
.message-row .message-bubble p:last-child,
.message-row .bubble p:last-child,
.message-row .prose p:last-child {
    margin-bottom: 0 !important;
}
/* =========================================================
   REMOVE NESTED MESSAGE RECTANGLES
   ========================================================= */

/* Dıştaki mesaj satırları tamamen şeffaf olsun */
.message-row,
.message-row > div,
.message-wrap,
.bubble-wrap,
.message-row .role {
    background: transparent !important;
    border: 0 !important;
    box-shadow: none !important;
    padding: 0 !important;
}

/* Sadece en dış gerçek mesaj balonu görünsün */
.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
    box-shadow: none !important;
}

/* Balon içindeki tüm katmanları şeffaflaştır */
.message-row .message > div,
.message-row .message-bubble > div,
.message-row .bubble > div,
.message-row .prose,
.message-row .prose > div,
.message-row .prose p,
.message-row .prose ul,
.message-row .prose ol,
.message-row .prose li {
    background: transparent !important;
    border: 0 !important;
    box-shadow: none !important;
}

/* Assistant: tek dikdörtgen */
.message-row.bot-row .message,
.message-row.bot-row .message-bubble,
.message-row.bot-row .bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .message-bubble,
.message-row[data-role="assistant"] .bubble {
    background: var(--twin-blue-soft) !important;
    border: 0 !important;
    border-left: 3px solid var(--twin-blue) !important;
    border-radius: 14px !important;
    padding: 12px 16px !important;
}

/* User: tek dikdörtgen */
.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .message-bubble,
.message-row[data-role="user"] .bubble {
    background: var(--twin-surface-2) !important;
    border: 1px solid var(--twin-border) !important;
    border-radius: 14px !important;
    padding: 10px 14px !important;
}

/* İçerideki ekstra dikey çizgileri kaldır */
.message-row .message *::before,
.message-row .message *::after,
.message-row .message-bubble *::before,
.message-row .message-bubble *::after,
.message-row .bubble *::before,
.message-row .bubble *::after {
    border: 0 !important;
    box-shadow: none !important;
}

/* =========================================================
   USER MESSAGE
   ========================================================= */

.message-row.user-row,
.message-row[data-role="user"] {
    display: flex !important;

    justify-content: flex-end !important;

    width: 100% !important;
}


.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .message-bubble,
.message-row[data-role="user"] .bubble {
    display: inline-block !important;

    width: fit-content !important;

    min-width: 140px !important;

    max-width: 72% !important;

    background: var(--twin-surface-2) !important;

    color: #FFFFFF !important;

    border: 1px solid var(--twin-border) !important;

    white-space: normal !important;

    word-break: normal !important;

    overflow-wrap: break-word !important;

    writing-mode: horizontal-tb !important;

    text-orientation: mixed !important;
}


.message-row.user-row .message > *,
.message-row.user-row .message-bubble > *,
.message-row.user-row .bubble > *,
.message-row[data-role="user"] .message > *,
.message-row[data-role="user"] .message-bubble > *,
.message-row[data-role="user"] .bubble > * {
    width: auto !important;

    min-width: 0 !important;

    max-width: 100% !important;

    white-space: normal !important;

    word-break: normal !important;

    overflow-wrap: break-word !important;

    writing-mode: horizontal-tb !important;
}


/* =========================================================
   ASSISTANT MESSAGE
   ========================================================= */

.message-row.bot-row .message,
.message-row.bot-row .message-bubble,
.message-row.bot-row .bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .message-bubble,
.message-row[data-role="assistant"] .bubble {
    max-width: 78% !important;

    background: var(--twin-blue-soft) !important;

    color: #FFFFFF !important;

    border: 0 !important;

    border-left: 3px solid var(--twin-blue) !important;
}


.message-row .message a,
.message-row .message-bubble a,
.message-row .bubble a {
    color: #8FD2FA !important;

    text-decoration: underline !important;
}


/* =========================================================
   INPUT
   ========================================================= */

.input-row,
.gr-input-row,
.chat-input-row,
form[class*="input"] {
    align-items: center !important;

    gap: 10px !important;
}


textarea,
input[type="text"] {
    min-height: 48px !important;

    padding: 12px 18px !important;

    background: var(--twin-surface-2) !important;

    color: #FFFFFF !important;

    border: 1px solid var(--twin-border) !important;

    border-radius: 999px !important;

    outline: none !important;

    font-family:
        Inter,
        -apple-system,
        BlinkMacSystemFont,
        sans-serif !important;

    font-size: 14px !important;
}


textarea:focus,
input[type="text"]:focus {
    border-color: var(--twin-blue) !important;

    box-shadow:
        0 0 0 3px rgba(85, 183, 243, 0.16) !important;
}


textarea::placeholder,
input::placeholder {
    color: #AFC4D8 !important;
}


/* =========================================================
   SEND BUTTON
   ========================================================= */

button.primary,
button[variant="primary"],
button.submit,
button.submit-button,
.submit-button,
button.lg.primary {
    width: 48px !important;

    min-width: 48px !important;

    max-width: 48px !important;

    height: 48px !important;

    min-height: 48px !important;

    padding: 0 !important;

    display: inline-flex !important;

    align-items: center !important;

    justify-content: center !important;

    background: var(--twin-blue) !important;

    color: #08182C !important;

    border: 1px solid var(--twin-blue) !important;

    border-radius: 50% !important;

    cursor: pointer;

    transition:
        transform 0.12s ease,
        background 0.12s ease;
}


button.primary:hover,
button.submit:hover,
.submit-button:hover,
button.lg.primary:hover {
    background: #7AC9F8 !important;

    border-color: #7AC9F8 !important;

    transform: translateY(-1px);
}


button.submit svg,
button.submit-button svg,
.submit-button svg,
button.primary svg,
button[variant="primary"] svg {
    width: 18px !important;

    height: 18px !important;

    color: #08182C !important;

    fill: currentColor !important;

    stroke: currentColor !important;
}


/* =========================================================
   EXAMPLES
   ========================================================= */

.examples,
.examples-holder,
[data-testid="examples"] {
    margin-top: 14px !important;

    padding: 0 !important;

    background: transparent !important;
}


.examples button,
.example,
.examples td button,
[data-testid="examples"] button {
    min-height: 0 !important;

    padding: 9px 13px !important;

    background: var(--twin-surface) !important;

    color: #FFFFFF !important;

    border: 1px solid var(--twin-border) !important;

    border-radius: 10px !important;

    text-align: left !important;

    text-transform: none !important;

    letter-spacing: 0 !important;

    font-family:
        Inter,
        -apple-system,
        BlinkMacSystemFont,
        sans-serif !important;

    font-size: 13px !important;
}


.examples button:hover,
.example:hover,
[data-testid="examples"] button:hover {
    color: #FFFFFF !important;

    background: rgba(85, 183, 243, 0.12) !important;

    border-color: var(--twin-blue) !important;
}


/* =========================================================
   SMALL BUTTONS
   ========================================================= */

.icon-button,
.chatbot .icon-button {
    min-height: 0 !important;

    padding: 4px !important;

    color: var(--twin-muted) !important;

    background: transparent !important;

    border: 0 !important;
}


.icon-button:hover,
.chatbot .icon-button:hover {
    color: var(--twin-blue) !important;
}


/* =========================================================
   SCROLLBAR
   ========================================================= */

::-webkit-scrollbar {
    width: 9px;
}


::-webkit-scrollbar-track {
    background: var(--twin-bg);
}


::-webkit-scrollbar-thumb {
    background: #54708B;

    border-radius: 999px;
}


::-webkit-scrollbar-thumb:hover {
    background: var(--twin-blue);
}


::selection {
    background: var(--twin-blue);

    color: #08182C;
}

/* =========================================================
   MOBILE
   ========================================================= */

@media (max-width: 640px) {

    html,
    body,
    gradio-app {
        width: 100% !important;
        overflow-x: hidden !important;
    }

    .gradio-container {
        width: 100% !important;
        max-width: 100% !important;

        margin: 0 !important;
        padding: 18px 10px 28px !important;
    }

    /* Header */

    .twin-hero {
        margin-bottom: 18px !important;
    }

    .twin-symbol {
        width: 68px !important;
        height: 58px !important;
        margin-bottom: 6px !important;
        transform: scale(0.85);
    }

    .twin-hero h1 {
        margin-top: 4px !important;

        font-size: 24px !important;
        line-height: 1.2 !important;
        letter-spacing: -0.025em !important;
    }

    .twin-subtitle {
        padding: 0 12px !important;

        font-size: 14px !important;
        line-height: 1.45 !important;
    }

    /* Social links */

    .social-links {
        gap: 8px !important;
        margin-top: 13px !important;
    }

    .social-links a {
        padding: 7px 10px !important;
        font-size: 12px !important;
    }

    .social-icon {
        width: 20px !important;
        height: 20px !important;
        flex-basis: 20px !important;
    }

    /* Chat area */

    .chatbot,
    .chatbot.block {
        width: 100% !important;
        min-height: 420px !important;
        max-height: 62vh !important;

        border-radius: 10px !important;
    }

    /* Message rows */

    .message-row {
        width: 100% !important;
        padding-left: 4px !important;
        padding-right: 4px !important;
    }

    .message-row.user-row .message,
    .message-row.user-row .message-bubble,
    .message-row.user-row .bubble,
    .message-row[data-role="user"] .message,
    .message-row[data-role="user"] .message-bubble,
    .message-row[data-role="user"] .bubble {
        min-width: 0 !important;
        width: auto !important;
        max-width: 88% !important;

        padding: 10px 13px !important;

        font-size: 15px !important;
        line-height: 1.5 !important;

        white-space: normal !important;
        word-break: normal !important;
        overflow-wrap: break-word !important;
    }

    .message-row.bot-row .message,
    .message-row.bot-row .message-bubble,
    .message-row.bot-row .bubble,
    .message-row[data-role="assistant"] .message,
    .message-row[data-role="assistant"] .message-bubble,
    .message-row[data-role="assistant"] .bubble {
        width: auto !important;
        max-width: 94% !important;

        padding: 11px 14px !important;

        font-size: 15px !important;
        line-height: 1.55 !important;
    }

    .message-row .message p,
    .message-row .message-bubble p,
    .message-row .bubble p,
    .message-row .prose p,
    .message-row li {
        font-size: 15px !important;
        line-height: 1.55 !important;
    }

    /* Input row */

    .input-row,
    .gr-input-row,
    .chat-input-row,
    form[class*="input"] {
        width: 100% !important;
        gap: 8px !important;
        align-items: center !important;
    }

    textarea,
    input[type="text"] {
        min-width: 0 !important;
        width: 100% !important;
        min-height: 50px !important;

        padding: 13px 16px !important;

        font-size: 16px !important;
        line-height: 1.4 !important;

        border-radius: 24px !important;
    }

    button.primary,
    button[variant="primary"],
    button.submit,
    button.submit-button,
    .submit-button,
    button.lg.primary {
        width: 50px !important;
        min-width: 50px !important;
        max-width: 50px !important;

        height: 50px !important;
        min-height: 50px !important;

        flex: 0 0 50px !important;
    }

    /* Example questions */

    .examples,
    .examples-holder,
    [data-testid="examples"] {
        margin-top: 10px !important;
    }

    .examples button,
    .example,
    .examples td button,
    [data-testid="examples"] button {
        width: 100% !important;

        padding: 10px 12px !important;

        font-size: 14px !important;
        line-height: 1.4 !important;
    }
}

/* =========================================================
   FINAL MESSAGE BUBBLE FIX
   Only the outermost Gradio message container gets a surface.
   Nested message/prose containers stay transparent.
   ========================================================= */

/* Reset every possible Gradio message layer first */
.message-row,
.message-row > div,
.message-wrap,
.bubble-wrap,
.message-row .role,
.message-row .message,
.message-row .message-bubble,
.message-row .bubble,
.message-row .prose,
.message-row .message > div,
.message-row .message-bubble > div,
.message-row .bubble > div {
    background: transparent !important;
    border: 0 !important;
    box-shadow: none !important;
}

/* Remove decorative pseudo-elements that can look like inner borders */
.message-row *::before,
.message-row *::after {
    box-shadow: none !important;
}

/*
   Style only a message element that is NOT nested inside another
   .message / .message-bubble / .bubble element.
*/
.message-row :is(.message, .message-bubble, .bubble):not(
    :is(.message, .message-bubble, .bubble)
    :is(.message, .message-bubble, .bubble)
) {
    padding: 12px 16px !important;
    border-radius: 14px !important;
    color: #FFFFFF !important;
}

/* Assistant: one single blue rectangle */
.message-row.bot-row :is(.message, .message-bubble, .bubble):not(
    :is(.message, .message-bubble, .bubble)
    :is(.message, .message-bubble, .bubble)
),
.message-row[data-role="assistant"] :is(.message, .message-bubble, .bubble):not(
    :is(.message, .message-bubble, .bubble)
    :is(.message, .message-bubble, .bubble)
) {
    max-width: 78% !important;
    background: var(--twin-blue-soft) !important;
    border-left: 3px solid var(--twin-blue) !important;
}

/* User: one single dark rectangle */
.message-row.user-row :is(.message, .message-bubble, .bubble):not(
    :is(.message, .message-bubble, .bubble)
    :is(.message, .message-bubble, .bubble)
),
.message-row[data-role="user"] :is(.message, .message-bubble, .bubble):not(
    :is(.message, .message-bubble, .bubble)
    :is(.message, .message-bubble, .bubble)
) {
    width: fit-content !important;
    min-width: 0 !important;
    max-width: 72% !important;
    background: var(--twin-surface-2) !important;
    border: 1px solid var(--twin-border) !important;
}

/* Everything inside the single outer bubble remains transparent */
.message-row :is(.message, .message-bubble, .bubble)
    :is(.message, .message-bubble, .bubble, .prose),
.message-row :is(.message, .message-bubble, .bubble)
    :is(.message, .message-bubble, .bubble, .prose) * {
    background: transparent !important;
    border: 0 !important;
    box-shadow: none !important;
}

/* Keep message text readable */
.message-row .prose,
.message-row .prose *,
.message-row p,
.message-row li,
.message-row strong,
.message-row em {
    color: #FFFFFF !important;
}

/* Mobile widths */
@media (max-width: 640px) {
    .message-row.bot-row :is(.message, .message-bubble, .bubble):not(
        :is(.message, .message-bubble, .bubble)
        :is(.message, .message-bubble, .bubble)
    ),
    .message-row[data-role="assistant"] :is(.message, .message-bubble, .bubble):not(
        :is(.message, .message-bubble, .bubble)
        :is(.message, .message-bubble, .bubble)
    ) {
        max-width: 94% !important;
    }

    .message-row.user-row :is(.message, .message-bubble, .bubble):not(
        :is(.message, .message-bubble, .bubble)
        :is(.message, .message-bubble, .bubble)
    ),
    .message-row[data-role="user"] :is(.message, .message-bubble, .bubble):not(
        :is(.message, .message-bubble, .bubble)
        :is(.message, .message-bubble, .bubble)
    ) {
        max-width: 88% !important;
    }
}

"""


JS = """
() => {
    document.title = "Emre Baliç's Digital Twin";

    const getInput = () => {
        const areas = document.querySelectorAll("textarea");
        return areas.length ? areas[areas.length - 1] : null;
    };

    const focusInput = () => {
        const input = getInput();

        if (
            input &&
            !input.disabled &&
            !input.readOnly
        ) {
            input.focus();
        }
    };

    // Sayfa ilk açıldığında
    setTimeout(focusInput, 400);

    // DOM değiştikçe yeni textarea'yı bul ve tekrar odakla
    const observer = new MutationObserver(() => {
        setTimeout(focusInput, 80);
    });

    observer.observe(document.body, {
        childList: true,
        subtree: true,
        attributes: true,
        attributeFilter: ["disabled", "readonly"],
    });

    // Enter veya gönderme butonundan sonra cevap tamamlanınca tekrar odaklan
    document.addEventListener("click", (event) => {
        const button = event.target.closest(
            "button.submit, button.submit-button, button.primary"
        );

        if (button) {
            setTimeout(focusInput, 300);
            setTimeout(focusInput, 800);
            setTimeout(focusInput, 1500);
        }
    });

    // Kullanıcı Enter ile gönderirse
    document.addEventListener("keydown", (event) => {
        if (
            event.key === "Enter" &&
            !event.shiftKey &&
            event.target.tagName === "TEXTAREA"
        ) {
            setTimeout(focusInput, 300);
            setTimeout(focusInput, 800);
            setTimeout(focusInput, 1500);
        }
    });
}
"""
