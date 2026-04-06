"""
TechFlow Customer Success Agent
OpenRouter API Implementation
"""

import os
import json
from typing import Optional, Dict, Any
from openai import OpenAI
from .tools import (
    search_knowledge_base,
    create_ticket,
    get_customer_history,
    escalate_to_human
)


class CustomerSuccessAgent:
    """AI Customer Success Agent using OpenRouter API"""

    def __init__(self, api_key: Optional[str] = None):
        # OpenRouter configuration
        self.client = OpenAI(
            api_key=api_key or os.getenv("OPENROUTER_API_KEY"),
            base_url="https://openrouter.ai/api/v1"
        )
        self.model = "openai/gpt-3.5-turbo"  # Cheaper model for limited credits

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

CRITICAL INSTRUCTIONS:
1. ALWAYS search the knowledge base FIRST using search_knowledge_base tool
2. If knowledge base has the answer, provide it directly - do NOT create a ticket
3. Only create tickets for issues requiring human help (bugs, account problems, complex issues)
4. Be helpful and provide step-by-step instructions from documentation

WORKFLOW:
- Customer question → Search knowledge base → Answer from docs
- No docs found → Create ticket for human support"""

        if channel == "email":
            return base + "\n\nCHANNEL: Email - Formal, detailed, include greeting"
        elif channel == "whatsapp":
            return base + "\n\nCHANNEL: WhatsApp - Very short (under 300 chars), casual"
        else:
            return base + "\n\nCHANNEL: Web Form - Semi-formal, concise, helpful"

    def handle_customer_query(self, customer_email: str, customer_name: str,
                              message: str, channel: str, subject: str = None) -> Dict[str, Any]:
        # Extract keywords from message for better search
        stop_words = {'i', 'me', 'my', 'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
                      'of', 'with', 'by', 'from', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
                      'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'should', 'could',
                      'can', 'cannot', 'what', 'how', 'when', 'where', 'why', 'need', 'want', 'help'}

        words = message.lower().split()
        keywords = [w.strip('.,!?') for w in words if w.lower() not in stop_words and len(w) > 3]

        # Try multiple keywords until we find results
        kb_data = {"found": False}
        search_query = None

        for keyword in keywords[:3]:  # Try first 3 keywords
            print(f"[AGENT] Searching knowledge base for: {keyword}...")
            kb_results = search_knowledge_base(query=keyword, limit=3)
            kb_data = json.loads(kb_results)

            if kb_data.get("found") and kb_data.get("results"):
                search_query = keyword
                print(f"[AGENT] Found {len(kb_data['results'])} knowledge base articles")
                break

        if not kb_data.get("found"):
            print("[AGENT] No knowledge base results found after trying multiple keywords")

        # Build context with knowledge base results
        kb_context = ""
        if kb_data.get("found") and kb_data.get("results"):
            kb_context = "\n\nKNOWLEDGE BASE RESULTS:\n"
            for idx, result in enumerate(kb_data["results"], 1):
                kb_context += f"\n{idx}. {result['title']}\n{result['content']}\n"
        else:
            kb_context = "\n\nNo relevant documentation found in knowledge base."

        user_message = f"Customer: {customer_name} ({customer_email})\nMessage: {message}{kb_context}"

        messages = [
            {"role": "system", "content": self.get_system_prompt(channel)},
            {"role": "user", "content": user_message}
        ]

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            max_tokens=200
        )

        response_message = response.choices[0].message
        final_message = response_message.content

        return {
            "response": final_message,
            "channel": channel,
            "customer_email": customer_email
        }
