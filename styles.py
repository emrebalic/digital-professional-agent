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

    .gradio-container {
        padding: 22px 14px 34px !important;
    }


    .twin-symbol {
        transform: scale(0.9);
    }


    .twin-hero h1 {
        font-size: 25px !important;
    }


    .message-row.user-row .message,
    .message-row.user-row .message-bubble,
    .message-row.user-row .bubble,
    .message-row[data-role="user"] .message,
    .message-row[data-role="user"] .message-bubble,
    .message-row[data-role="user"] .bubble,
    .message-row.bot-row .message,
    .message-row.bot-row .message-bubble,
    .message-row.bot-row .bubble,
    .message-row[data-role="assistant"] .message,
    .message-row[data-role="assistant"] .message-bubble,
    .message-row[data-role="assistant"] .bubble {
        max-width: 88% !important;
    }
}
"""


JS = """
() => {

    document.title = "Emre Baliç's Digital Twin";


    const focusInput = () => {

        const areas =
            document.querySelectorAll("textarea");


        if (areas.length) {

            areas[areas.length - 1].focus();

        }

    };


    setTimeout(
        focusInput,
        300
    );


    const watchTextarea = (area) => {

        if (area.dataset.twinWatched) {
            return;
        }


        area.dataset.twinWatched = "1";


        let wasDisabled =
            area.disabled ||
            area.readOnly;


        new MutationObserver(() => {

            const isDisabled =
                area.disabled ||
                area.readOnly;


            if (
                wasDisabled &&
                !isDisabled
            ) {

                area.focus();

            }


            wasDisabled =
                isDisabled;

        }).observe(
            area,
            {
                attributes: true,
                attributeFilter: [
                    "disabled",
                    "readonly"
                ],
            }
        );

    };


    const scan = () => {

        document
            .querySelectorAll("textarea")
            .forEach(watchTextarea);

    };


    setTimeout(
        scan,
        500
    );


    new MutationObserver(scan)
        .observe(
            document.body,
            {
                childList: true,
                subtree: true,
            }
        );
}
"""
