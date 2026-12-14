import os
import unittest

import requests

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    load_dotenv = None


class LiveGroqRequestTests(unittest.TestCase):
    @unittest.skipUnless(os.getenv("GROQ_API_KEY"), "GROQ_API_KEY is not configured")
    def test_text_model_returns_valid_assistant_response(self):
        api_key = os.getenv("GROQ_API_KEY", "")
        model = os.getenv("AI_MODEL") or "llama-3.3-70b-versatile"

        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}",
            },
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": "You are a concise agriculture assistant."},
                    {"role": "user", "content": "Reply with exactly one sentence about soil moisture for wheat."},
                ],
                "max_tokens": 64,
                "temperature": 0.2,
            },
            timeout=30,
        )

        self.assertEqual(response.status_code, 200, f"HTTP {response.status_code}: AI request failed")
        payload = response.json()
        self.assertIn("choices", payload)
        self.assertTrue(payload["choices"])
        message = payload["choices"][0]["message"]
        self.assertIn("content", message)
        self.assertTrue(str(message["content"]).strip())


if __name__ == "__main__":
    unittest.main()
