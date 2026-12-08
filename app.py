import os
import uuid
from flask import Flask, render_template, request, jsonify, session
from dotenv import load_dotenv
from chatbot import Chatbot
from memory import ConversationMemory

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-this-secret-key-before-deployment")
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024

memory = ConversationMemory(max_messages=int(os.getenv("MAX_HISTORY_MESSAGES", "20")))
chatbot = Chatbot()

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Please enter a message."}), 400
    if len(message) > 4000:
        return jsonify({"error": "Please keep your message under 4,000 characters."}), 400

    conversation_id = session.get("conversation_id")
    if not conversation_id:
        conversation_id = str(uuid.uuid4())
        session["conversation_id"] = conversation_id

    history = memory.get(conversation_id)
    try:
        answer = chatbot.reply(message, history)
        memory.add_exchange(conversation_id, message, answer)
        return jsonify({"reply": answer})
    except Exception as exc:
        app.logger.exception("Chat request failed")
        return jsonify({"error": str(exc)}), 502

@app.post("/api/clear")
def clear_chat():
    conversation_id = session.get("conversation_id")
    if conversation_id:
        memory.clear(conversation_id)
    session.pop("conversation_id", None)
    return jsonify({"message": "Conversation cleared."})

@app.get("/api/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "false").lower() == "true"
    )
