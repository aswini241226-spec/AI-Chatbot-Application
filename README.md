# Nova AI — AI Chatbot Application

A Python + Flask web chatbot powered by Google's Gemini API. It provides AI-generated answers, session-based conversation memory, follow-up question support, a typing indicator, and a New Conversation button.

## Features

- Responsive chat interface with suggested prompts
- AI-generated answers using the Gemini API
- Conversation context for follow-up questions
- New Conversation button to clear the current session
- Typing/loading indicator
- Clear validation and API/network error messages
- System prompt that encourages accurate answers and discourages invented information
- Basic automated tests for conversation memory

## Technology

- Python 3.10+
- Flask (backend web server)
- HTML, CSS, JavaScript (frontend)
- Google Gemini API (LLM)
- `requests` and `python-dotenv`

## 1. Get a Gemini API key

Create an API key in Google AI Studio: https://aistudio.google.com/app/apikey

Keep the key private. Do not paste it into source code or commit it to GitHub.

## 2. Set up the project

Open a terminal in this project folder.

### Windows

```bash
py -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
copy .env.example .env
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and replace `your_gemini_api_key_here` with your API key. You can keep the default model initially. If that model is unavailable to your account, change `GEMINI_MODEL` to a model currently available in Google AI Studio.

## 3. Run the chatbot

```bash
python app.py
```

Open this address in your browser:

http://127.0.0.1:5000

Stop the server with `Ctrl + C`.

## 4. Test

With the virtual environment activated, run:

```bash
python -m unittest discover -s tests -v
```

Then follow the manual test plan in `tests/test_questions.md`.

## Project structure

```text
ai-chatbot-application/
├── app.py
├── chatbot.py
├── llm_handler.py
├── memory.py
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
├── tests/
│   ├── test_memory.py
│   └── test_questions.md
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## How conversation memory works

Each browser session receives a conversation ID stored in Flask's signed session cookie. The server stores the conversation messages in a Python dictionary and sends recent messages with the next user prompt. The New Conversation button clears that session's stored history.

**Important:** This is in-memory storage for a learning project. Conversations are lost when the server restarts, and this approach is not suitable for multi-worker production deployment. Use a database or shared cache for persistent, scalable storage.

## API key and security notes

- `.env` is excluded from Git using `.gitignore`; never upload your real API key.
- `.env.example` contains placeholders only.
- Change `FLASK_SECRET_KEY` before deployment.
- Keep `FLASK_DEBUG=false` outside local development.
- This starter project does not include user accounts, persistent chat storage, rate limiting, or production-grade abuse protection.

## Troubleshooting

**“Gemini API key is missing”** — Make sure `.env` exists in the project root and contains `GEMINI_API_KEY=...`. Restart Flask after editing it.

**Invalid API key** — Check that the key is copied correctly and is active.

**Model not found / unavailable** — Set `GEMINI_MODEL` to a model currently available in your Google AI Studio account.

**Connection or timeout error** — Check your internet connection and try again.

## GitHub upload

1. Create a new GitHub repository.
2. Make sure `.env` is not included.
3. In the project folder, run:

```bash
git init
git add .
git commit -m "Create AI chatbot application"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Replace the remote URL with your own repository URL.
