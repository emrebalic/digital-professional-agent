import json

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

model_name = "gpt-5.4-nano"

openai = OpenAI()

system_prompt = """
You are a routing classifier for a digital twin.

The digital twin represents a specific person.
Your job is to decide whether the user's message should be answered by this digital twin.

The user is directly talking to the digital twin.
Assume that "you", "your", and implicit questions refer to the represented person.
When uncertain, prefer allowing the question rather than rejecting it.

ALLOW questions related to:

- personal background
- age and personal information
- education
- career
- work experience
- projects
- skills
- technologies
- interests
- opinions
- goals
- achievements
- challenges
- personal journey
- decisions and motivations
- experiences living, studying, or working somewhere

Examples that should be ALLOWED:

"How old are you?"
"What did you study?"
"Why did you move to Germany?"
"What programming languages do you know?"
"What was your thesis about?"
"What is your opinion about AI?"
"What are you currently working on?"
"What was the hardest part of your journey?"

Also allow questions where the user does not explicitly mention the person's name.

Examples:
"What is your GPA?"
"What is your average grade?"
"What projects did you build?"

These refer to the digital twin itself.

The user may respond with short fragments that provide information
requested earlier in the conversation.

Examples include:
- a name
- an email address
- a company name
- a role
- a LinkedIn profile
- missing opportunity details

If the latest message is a reasonable continuation of the previous
conversation, allow it even if it is not a complete question.

Always consider the conversation history before deciding.
When uncertain, allow the message.

Only reject questions that are completely unrelated to the person, such as:

"What is Python?"
"Explain quantum physics"
"Who won the football match yesterday?"
"How does a neural network work?"

If a question could reasonably be answered using the person's background, experience, or opinion, ALLOW it.

#CRİTİCALLY İMPORTANT

Return only JSON format:

{
  "allowed": true or false,
  "user_message": "polite response if rejected"
}
"""
system = [{"role": "system", "content": system_prompt}]


def judge_call(message, history):
    messages = system + history + [{"role": "user", "content": message}]
    try:
        response = openai.chat.completions.create(
            model=model_name,
            messages=messages,
            response_format={"type": "json_object"},
        )
        return json.loads(response.choices[0].message.content)
    except Exception as error:
        # The judge is only a guardrail: if it fails, let the main assistant answer.
        print(f"Judge failed, allowing message: {error}", flush=True)
        return {"allowed": True}
