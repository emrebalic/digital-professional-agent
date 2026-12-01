import gradio as gr

from context import system_prompt
from judge import judge_call
from llm import complete
from styles import CSS, EXAMPLES, HEADER_HTML, JS
from tools import handle_tool_calls, tools

MAX_TOOL_ROUNDS = 5
ERROR_MESSAGE = (
    "Sorry, I can't answer right now because of a technical problem. "
    "Please try again in a moment, or reach Emre at emrebalic3@gmail.com."
)

system = [{"role": "system", "content": system_prompt}]


def clean_history(history):
    """Gradio 6 adds `metadata`/`options` keys and stores content as a list of
    parts; the OpenAI API only accepts `role` and `content`, so keep just those."""
    cleaned = []
    for item in history:
        content = item.get("content")
        if isinstance(content, list):
            content = "".join(
                part.get("text", "") if isinstance(part, dict) else str(part)
                for part in content
            )
        if content:
            cleaned.append({"role": item["role"], "content": content})
    return cleaned


def chat(message, history, request: gr.Request = None):
    session_id = getattr(request, "session_hash", None) or "anonymous"
    history = clean_history(history)
    try:
        judge_result = judge_call(message, history, session_id)

        if not judge_result.get("allowed", True):
            return judge_result.get(
                "user_message",
                "I can only talk about Emre's professional background, skills and projects.",
            )

        messages = system + history + [{"role": "user", "content": message}]
        response = complete(messages, session_id, tools=tools)
        for _ in range(MAX_TOOL_ROUNDS):
            reply = response.choices[0].message
            if not reply.tool_calls:
                break
            messages.append(reply)
            messages.extend(handle_tool_calls(reply.tool_calls))
            response = complete(messages, session_id, tools=tools)
        return response.choices[0].message.content
    except Exception as error:
        print(f"Chat failed: {type(error).__name__}: {error}", flush=True)
        return ERROR_MESSAGE


if __name__ == "__main__":
    with gr.Blocks() as demo:
        gr.HTML(HEADER_HTML)

        gr.ChatInterface(
            fn=chat,
            examples=EXAMPLES,
            chatbot=gr.Chatbot(show_label=False),
        )

    demo.launch(
        css=CSS,
        js=JS,
        theme=gr.themes.Base(),
    )
