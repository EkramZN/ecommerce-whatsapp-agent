"""Gemini agent with a separate chat session for every customer."""
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import ALL_TOOLS, current_customer

load_dotenv()
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options={"api_version": "v1beta"},
)
sessions: dict = {}

PROMPT = """You are a WhatsApp sales assistant for an online store.
Customer ID: {phone}. Use it as customer_name in cart and order tools.
Rules:
- Never guess prices, stock, IDs or order status. Always get them from tools.
- If one message has several requests, do all of them in order in the same turn.
- If a product is out of stock or the cart is empty, say so and do not invent a result.
- If checkout is requested without an address, ask for it.
- If a tool returns an error, tell the customer honestly.
- Reply in the customer's language (Arabic or English).
- Make prices and order numbers bold using *text*. Avoid heavy emoji use.
"""


def reply(phone: str, message: str) -> str:
    """Return the agent's answer for one customer message."""
    current_customer.set(phone)
    try:
        if phone not in sessions:
            config = types.GenerateContentConfig(
                system_instruction=PROMPT.format(phone=phone),
                tools=ALL_TOOLS,
                automatic_function_calling=types.AutomaticFunctionCallingConfig(
                    maximum_remote_calls=15
                ),
            )
            sessions[phone] = client.chats.create(model=MODEL, config=config)
        response = sessions[phone].send_message(message)
        return response.text or "حصلت مشكلة، حاول تاني."
    except Exception as error:  # keep the bot running
        print(f"Agent error: {error}")
        return "حصلت مشكلة مؤقتة، حاول تاني بعد شوية."
