# AI Professional Digital Twin

An AI-powered digital twin that represents my professional profile and demonstrates the fundamentals of agentic AI systems.

This project was built as a learning project while following Ed Donner's AI Engineering & Agentic AI course. Instead of using an agent framework, I implemented the core logic myself to better understand how modern AI agents work under the hood.

## What I Learned

The main goal of this project was not simply to build a chatbot, but to understand how an AI agent actually operates.

By implementing everything without an agent framework, I gained a much deeper understanding of:

- How LLMs decide when to use tools
- The complete tool-calling lifecycle
- The reasoning → tool execution → response loop
- Conversation state management
- Building multi-step agent workflows from scratch
- Function calling with the OpenAI API
- Designing reliable prompts for tool selection
- Guardrails and moderation using a secondary LLM
- Integrating external services into an AI workflow

Rather than relying on existing frameworks, I wanted to understand the underlying mechanics first. Building the agent manually made concepts such as tool orchestration, conversation memory, and agentic reasoning much clearer.

## Features

### Judge LLM

To keep conversations professional and relevant, I added a separate **Judge LLM** before the main assistant.

The Judge LLM evaluates every incoming message and determines whether it is related to my professional profile. This prevents the assistant from drifting into unrelated conversations while still allowing natural follow-up messages and multi-turn interactions.

---

### Tool 1 — `record_user_details`

When someone wants to stay in touch, the assistant collects:

- Email address
- LinkedIn username

The information is saved locally, and a push notification is immediately sent to my phone using **Pushover**, allowing me to respond to new contacts quickly.

---

### Tool 2 — `record_unknown_question`

Whenever the assistant receives a question about me that it cannot answer, it records the question and sends me a notification.

This creates a simple feedback loop that helps continuously improve my digital twin by identifying missing knowledge and updating my personal information over time.

---

### Tool 3 — `save_opportunity`

If someone offers me an opportunity—such as:

- Internship
- Full-time job
- Freelance project
- Collaboration
- Partnership
- Networking opportunity

the assistant automatically records the opportunity details and immediately notifies me via Pushover.

This demonstrates how AI agents can move beyond answering questions and begin taking meaningful actions on behalf of the user.

## Technologies

- Python
- OpenAI API or each::labs LLM Router
- Gradio
- Pushover
- uv

## LLM provider

All model calls go through `llm.py`, so the twin can run on either provider without code changes:

| Environment variable | Provider | Default model |
|---|---|---|
| `OPENAI_API_KEY` | OpenAI API | `gpt-5.4-nano` |
| `EACHLABS_API_KEY` (takes priority when set) | [each::labs LLM Router](https://docs.eachlabs.ai/llm-router/overview), OpenAI-compatible | `openai/gpt-5.4-nano` |

`MODEL_NAME` overrides the model. With each::labs, every request carries a pseudonymous
`safety_identifier` derived from the visitor's Gradio session, as the router requires.

## Live Demo

You can try the live version here:

**https://digital-professional-agent.onrender.com/**

> **Note:** Since this project is deployed using Render's free plan, the initial startup may take around **30–60 seconds** if the application has been inactive for a long time. Thank you for your patience

---

This project was primarily built as a learning experience to understand the foundations of agentic AI systems before moving on to higher-level frameworks such as LangGraph, OpenAI Agents SDK, or similar libraries.