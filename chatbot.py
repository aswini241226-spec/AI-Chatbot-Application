from llm_handler import LLMHandler

SYSTEM_PROMPT = """You are a helpful, friendly AI assistant.
Answer the user's question clearly and accurately.
Use the conversation history to understand follow-up questions.
If you are unsure or do not have enough information, say so instead of inventing facts.
Use simple language and organize longer answers with headings or bullet points when useful.
Do not claim to access personal files, devices, or private information unless the user has explicitly provided it in this chat."""

class Chatbot:
    def __init__(self):
        self.llm = LLMHandler()

    def reply(self, message, history):
        return self.llm.generate(message, history, SYSTEM_PROMPT)
