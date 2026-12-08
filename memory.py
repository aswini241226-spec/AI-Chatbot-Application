class ConversationMemory:
    """Simple in-memory conversation store, isolated by browser session."""

    def __init__(self, max_messages=20):
        self.max_messages = max(2, max_messages)
        self._conversations = {}

    def get(self, conversation_id):
        return list(self._conversations.get(conversation_id, []))

    def add_exchange(self, conversation_id, user_message, assistant_message):
        history = self._conversations.setdefault(conversation_id, [])
        history.extend([
            {"role": "user", "content": user_message},
            {"role": "assistant", "content": assistant_message}
        ])
        self._conversations[conversation_id] = history[-self.max_messages:]

    def clear(self, conversation_id):
        self._conversations.pop(conversation_id, None)
