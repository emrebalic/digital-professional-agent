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

judge_result = judge_call


system = [{"role": "system", "content": system_prompt}]


def chat(message, history):
    judge_result = judge_call(message)

    if not judge_result["allowed"]:
        return judge_result["user_message"]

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
