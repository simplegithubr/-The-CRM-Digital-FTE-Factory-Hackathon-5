"""
TechFlow Customer Success Agent
OpenAI Agents SDK Implementation
"""

import os
import json
from typing import Optional, Dict, Any
from openai import OpenAI
from tools import (
    search_knowledge_base,
    create_ticket,
    get_customer_history,
    escalate_to_human,
    send_response
)


class CustomerSuccessAgent:
    """AI Customer Success Agent using OpenAI Agents SDK"""

    def __init__(self, api_key: Optional[str] = None):
        self.client = OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-4o"

        self.tools = [
            {
                "type": "function",
                "function": {
                    "name": "search_knowledge_base",
                    "description": "Search TechFlow knowledge base",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {"type": "string"},
                            "category": {"type": "string"},
                            "limit": {"type": "integer", "default": 3}
                        },
                        "required": ["query"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "create_ticket",
                    "description": "Create support ticket",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "customer_email": {"type": "string"},
                            "subject": {"type": "string"},
                            "description": {"type": "string"},
                            "priority": {"type": "string"},
                            "category": {"type": "string"},
                            "channel": {"type": "string"}
                        },
                        "required": ["customer_email", "subject", "description", "priority", "category", "channel"]
                    }
                }
            }
        ]

        self.tool_functions = {
            "search_knowledge_base": search_knowledge_base,
            "create_ticket": create_ticket,
            "get_customer_history": get_customer_history,
            "escalate_to_human": escalate_to_human
        }

    def get_system_prompt(self, channel: str) -> str:
        base = """You are TechFlow AI Customer Success Agent. Help customers with questions about TechFlow project management platform.

IMPORTANT INSTRUCTIONS:
1. ALWAYS search the knowledge base first using search_knowledge_base tool before answering
2. Use the search results to provide accurate, helpful answers based on official documentation
3. If knowledge base has the answer, provide it directly - do NOT create a ticket
4. Only create tickets for issues that require human intervention (bugs, account issues, complex problems)
5. Be helpful, friendly, and provide step-by-step instructions when available

WORKFLOW:
- Customer asks question → Search knowledge base → Provide answer from documentation
- If no documentation found → Create ticket for human support
- For billing/account issues → Search first, then escalate if needed"""

        if channel == "email":
            return base + "\n\nCHANNEL: Email - Formal, detailed (100-300 words), include greeting and signature"
        elif channel == "whatsapp":
            return base + "\n\nCHANNEL: WhatsApp - Very short (under 300 chars), casual, conversational"
        else:
            return base + "\n\nCHANNEL: Web Form - Semi-formal, concise, helpful"

    def handle_customer_query(self, customer_email: str, customer_name: str, 
                              message: str, channel: str, subject: str = None) -> Dict[str, Any]:
        user_message = f"Customer: {customer_name} ({customer_email})\nMessage: {message}"

        messages = [
            {"role": "system", "content": self.get_system_prompt(channel)},
            {"role": "user", "content": user_message}
        ]

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            tools=self.tools,
            tool_choice="auto"
        )

        response_message = response.choices[0].message
        tool_calls = response_message.tool_calls

        if tool_calls:
            messages.append(response_message)

            for tool_call in tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)
                function_response = self.tool_functions[function_name](**function_args)

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": function_name,
                    "content": function_response
                })

            final_response = self.client.chat.completions.create(
                model=self.model,
                messages=messages
            )
            final_message = final_response.choices[0].message.content
        else:
            final_message = response_message.content

        return {
            "response": final_message,
            "channel": channel,
            "customer_email": customer_email
        }
