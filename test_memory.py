import unittest
from memory import ConversationMemory

class MemoryTests(unittest.TestCase):
    def test_add_and_get_exchange(self):
        memory = ConversationMemory()
        memory.add_exchange("abc", "Hello", "Hi!")
        self.assertEqual(memory.get("abc"), [
            {"role": "user", "content": "Hello"},
            {"role": "assistant", "content": "Hi!"}
        ])

    def test_history_limit(self):
        memory = ConversationMemory(max_messages=2)
        memory.add_exchange("abc", "one", "reply one")
        memory.add_exchange("abc", "two", "reply two")
        self.assertEqual(len(memory.get("abc")), 2)
        self.assertEqual(memory.get("abc")[0]["content"], "two")

    def test_clear(self):
        memory = ConversationMemory()
        memory.add_exchange("abc", "Hello", "Hi!")
        memory.clear("abc")
        self.assertEqual(memory.get("abc"), [])

if __name__ == "__main__":
    unittest.main()
