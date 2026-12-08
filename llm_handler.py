import os
import requests

class LLMHandler:
    """Google Gemini REST API adapter."""

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY", "").strip()
        self.model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()
        self.timeout = int(os.getenv("API_TIMEOUT_SECONDS", "45"))

    def generate(self, message, history, system_prompt):
        if not self.api_key:
            raise RuntimeError(
                "Gemini API key is missing. Add GEMINI_API_KEY to your .env file, "
                "then restart the app. See README.md for setup instructions."
            )

        contents = []
        for item in history:
            role = "user" if item["role"] == "user" else "model"
            contents.append({"role": role, "parts": [{"text": item["content"]}]})
        contents.append({"role": "user", "parts": [{"text": message}]})

        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{self.model}:generateContent"
        )
        payload = {
            "system_instruction": {"parts": [{"text": system_prompt}]},
            "contents": contents,
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 1200
            }
        }

        try:
            response = requests.post(
                url,
                params={"key": self.api_key},
                json=payload,
                timeout=self.timeout
            )
        except requests.Timeout:
            raise RuntimeError("The AI service took too long to respond. Please try again.")
        except requests.RequestException:
            raise RuntimeError("Could not connect to the AI service. Check your internet connection.")

        if response.status_code == 401 or response.status_code == 403:
            raise RuntimeError("The API key was rejected. Check GEMINI_API_KEY in your .env file.")
        if response.status_code == 429:
            raise RuntimeError("The AI service rate limit was reached. Wait a moment and try again.")
        if not response.ok:
            try:
                detail = response.json().get("error", {}).get("message", "Unknown API error")
            except ValueError:
                detail = "Unknown API error"
            raise RuntimeError(f"AI service error ({response.status_code}): {detail}")

        try:
            data = response.json()
            parts = data["candidates"][0]["content"]["parts"]
            answer = "".join(part.get("text", "") for part in parts).strip()
        except (KeyError, IndexError, TypeError, ValueError):
            raise RuntimeError("The AI service returned an unexpected response. Please try again.")

        if not answer:
            raise RuntimeError("The AI service returned an empty answer. Please try again.")
        return answer
