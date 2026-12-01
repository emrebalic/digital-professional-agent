import json
import os

import requests
from dotenv import load_dotenv

load_dotenv(override=True)

# for pushing notifications when connection recorded or unknown question asked
pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")
pushover_url = "https://api.pushover.net/1/messages.json"


def push_notification(text):
    try:
        requests.post(
            pushover_url,
            data={
                "token": pushover_token,
                "user": pushover_user,
                "message": text,
            },
            timeout=10,
        )
    except requests.RequestException as error:
        print(f"Pushover notification failed: {error}", flush=True)


# records name and email to a txt file
def record_user_details(
    email, linkedin, name="Name not provided", notes="not provided"
):

    push_notification(
        f"Recording interest from {name} with email {email} and linkedin username {linkedin} notes {notes}"
    )

    with open("connections.txt", "a", encoding="utf-8") as connections:
        connections.write(f"email: {email}, linkedin:{linkedin}, notes:{notes}\n")

    return "OK"


# notifies if an unknown question asked


def record_unknown_question(question):
    push_notification(f"Recording {question} asked that I couldn't answer")

    with open("unknown_questions.txt", "a", encoding="utf-8") as questions:
        questions.write(f"question : {question} \n")
    return "OK"


# if user offers an opportunity records that and notifies
def save_opportunity(name, company, email, opportunity_type, description):
    with open("opportunities.txt", "a", encoding="utf-8") as opportunity:
        opportunity.write(
            f" name : {name},email: {email}, company: {company}, opportunity_type:{opportunity_type}, description:{description} \n"
        )

    push_notification(f"new opportunity from {company} :)")
    return "OK"


# json description of funtions to send llm

record_user_details_json = {
    "name": "record_user_details",
    "description": "Use this tool to record that a user is interested in being in touch and provided an email address and linkedin username",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {
                "type": "string",
                "description": "The email address of this user",
            },
            "linkedin": {
                "type": "string",
                "description": "The linkedin username of this user",
            },
            "name": {
                "type": "string",
                "description": "The user's name, if they provided it",
            },
            "notes": {
                "type": "string",
                "description": "Any additional info about the conversation that's worth recording to give context",
            },
        },
        "required": ["email", "linkedin"],
        "additionalProperties": False,
    },
}


record_unknown_question_json = {
    "name": "record_unknown_question",
    "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {
                "type": "string",
                "description": "The question that couldn't be answered",
            },
        },
        "required": ["question"],
        "additionalProperties": False,
    },
}


save_opportunity_json = {
    "name": "save_opportunity",
    "description": """Use this tool whenever a user offers Emre any opportunity.

Examples:
- internship
- full-time job
- freelance work
- collaboration
- speaking invitation
- mentorship
- networking opportunity
- partnership
- business proposal
- startup opportunity

Always call this tool if someone offers or proposes any opportunity. """,
    "parameters": {
        "type": "object",
        "properties": {
            "email": {
                "type": "string",
                "description": "The email address of this user or company",
            },
            "company": {"type": "string", "description": "The name of this company"},
            "name": {
                "type": "string",
                "description": "The user's name who offered this opputunity",
            },
            "opportunity_type": {
                "type": "string",
                "description": "Type of oppurtunity like freelance job, normal job, advice ",
            },
            "description": {
                "type": "string",
                "description": "The definition of this oppurtunity",
            },
        },
        "required": ["name", "company", "email", "opportunity_type", "description"],
        "additionalProperties": False,
    },
}


tools = [
    {"type": "function", "function": record_user_details_json},
    {"type": "function", "function": record_unknown_question_json},
    {"type": "function", "function": save_opportunity_json},
]


# mapping functions for safe access
tool_map = {
    "record_user_details": record_user_details,
    "record_unknown_question": record_unknown_question,
    "save_opportunity": save_opportunity,
}


# calling tools that llm chosed


def handle_tool_calls(tool_calls):
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        print(f"Tool called:{tool_name}", flush=True)
        tool = tool_map.get(tool_name)
        try:
            arguments = json.loads(tool_call.function.arguments or "{}")
            result = tool(**arguments) if tool else "unknown tool: " + tool_name
        except Exception as error:
            print(f"Tool {tool_name} failed: {error}", flush=True)
            result = f"Tool {tool_name} failed"
        results.append(
            {
                "role": "tool",
                "content": json.dumps(result),
                "tool_call_id": tool_call.id,
            }
        )
    return results
