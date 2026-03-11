# ReAct Agent Framework

A minimal ReAct (Reason + Act) agent framework built from scratch in Python — no LangChain, no abstractions you didn't write yourself.

## What is a ReAct Agent?

ReAct is a pattern for building LLM-powered agents that reason step by step before acting.

The agent runs in a loop:

```
User Input → Think → Act (call a tool) → Observe → Think → Act → ... → Final Answer
```

Instead of answering immediately, the agent breaks problems down into steps, uses tools to gather information, and only responds when it has enough context to give a good answer.

## Goals

- Understand how LLM agents work under the hood
- Build every component from scratch — prompt, parser, tool registry, memory, agent loop
- Create a framework flexible enough to plug in any LLM or any tool
- No frameworks. No magic. Just Python and an LLM API.

## How It Works
```
from llms.gemini import GeminiLLM
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

llm = GeminiLLM(
    model_name= "gemini-2.5-flash-lite",
    api_key=api_key,
)

print(llm.invoke("Hi gemini"))
```

### 1. The Prompt drives everything
The system prompt tells the LLM how to behave — to reason before acting, what tools are available, and what format to respond in.

### 2. Tools are just functions with metadata
Each tool has a name, description, and parameters. The LLM reads the descriptions to decide which tool to call and when.

### 3. The Agent loop is the brain
The agent sends messages to the LLM, parses its response, executes the right tool, feeds the result back, and repeats — until the LLM produces a Final Answer.

### 4. Memory keeps context alive
Short-term memory is the messages list passed on every API call. Long-term memory is facts saved to disk between sessions — managed by the LLM itself via a `remember` tool.

## Project Structure

```
react_agent/
│
├── llms/
│   ├── __init__.py
│   └── gemini.py          # GeminiLLM — wraps the API behind a common interface
│
├── tools/
│   ├── __init__.py
│   └── base.py            # Tool class — name, description, params, function
│
├── memory/
│   ├── __init__.py
│   └── memory.py          # Memory — short-term (messages) + long-term (JSON)
│
├── agent.py               # Agent — the main loop
├── prompt.py              # System prompt template
├── parser.py              # Parses LLM text output into structured actions
└── main.py                # Entry point — wires everything together
```

## Built With

- Python 3.11+
- Google Gemini API
- No agent frameworks