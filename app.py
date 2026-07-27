import os

import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

openai_api_key = os.getenv("OPENAI_API_KEY")

if openai_api_key:
    print("api key found")

else:
    print("api key couldnt found")


openai = OpenAI()

"""
user_prompt = " give me a reasonable expalanations about world is flat "

messages = [{"role": "user", "content": user_prompt}]

response = openai.chat.completions.create(model="gpt-5.4-nano", messages=messages)
print(response.choices[0].message.content)
"""


model_name = "gpt-5.4-nano"


def chat(message, history):

    messages = (
        [{"role": "system", "content": "You are a useful asistant chatbot"}]
        + history
        + [{"role": "user", "content": message}]
    )

    response = openai.chat.completions.create(model=model_name, messages=messages)
    return response.choices[0].message.content


gr.ChatInterface(chat).launch(inbrowser=True)
