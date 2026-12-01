import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI

from context import system_prompt
from judge import judge_call
from styles import CSS, EXAMPLES, HEADER_HTML, JS
from tools import handle_tool_calls, tools

load_dotenv(override=True)

model_name = "gpt-5.4-nano"

openai = OpenAI()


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


def chat(message, history):
    history = clean_history(history)
    judge_result = judge_call(message, history)

    if not judge_result.get("allowed", True):
        return judge_result.get(
            "user_message",
            "I can only talk about Emre's professional background, skills and projects.",
        )

    messages = system + history + [{"role": "user", "content": message}]
    response = openai.chat.completions.create(
        model=model_name, messages=messages, tools=tools
    )
    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        results = handle_tool_calls(tool_calls)
        messages.append(message)
        messages.extend(results)
        response = openai.chat.completions.create(
            model=model_name, messages=messages, tools=tools
        )
    return response.choices[0].message.content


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
