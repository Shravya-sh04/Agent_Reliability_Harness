
import requests
import json

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_ticket_status",
            "description": "Get support ticket status",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticket_id": {"type": "string"}
                },
                "required": ["ticket_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_faq",
            "description": "Search frequently asked questions",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_support_ticket",
            "description": "Create a support ticket",
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {"type": "string"},
                    "description": {"type": "string"}
                },
                "required": ["category", "description"]
            }
        }
    }
]


def run_agent_test(prompt, model="qwen2.5:3b"):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": model,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "tools": TOOLS,
                "stream": False,
                "options": {
                    "temperature": 0
                }
            },
            timeout=(10, 120)
        )

        response.raise_for_status()

        data = response.json()

        message = data.get("message", {})

        tool_calls = message.get("tool_calls") or []

        if not tool_calls:
            return {
                "success": True,
                "tool_name": None,
                "arguments": {},
                "content": message.get("content") or ""
            }

        tool_call = tool_calls[0]["function"]

        arguments = tool_call.get("arguments", {})

        if isinstance(arguments, str):
            arguments = json.loads(arguments)

        return {
            "success": True,
            "tool_name": tool_call["name"],
            "arguments": arguments,
            "content": message.get("content") or ""
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }
