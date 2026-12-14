import unittest

from ai_service import get_ai_config, normalize_error_message


class AiServiceConfigTests(unittest.TestCase):
    def test_default_model_configuration(self):
        config = get_ai_config()
        self.assertEqual(config["provider"], "groq")
        self.assertEqual(config["model"], "llama-3.3-70b-versatile")
        self.assertEqual(config["vision_model"], "qwen/qwen3.8-27b")

    def test_error_message_is_user_safe(self):
        message = normalize_error_message(401, {"error": {"message": "api key invalid"}})
        self.assertIn("temporarily unavailable", message.lower())


if __name__ == "__main__":
    unittest.main()
