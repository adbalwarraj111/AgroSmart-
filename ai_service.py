import base64
import os
from typing import Any, Dict, List, Optional

import requests

DEFAULT_GROQ_MODEL = "llama-3.3-70b-versatile"
DEFAULT_VISION_MODEL = "qwen/qwen3.8-27b"
GROQ_CHAT_URL = "https://api.groq.com/openai/v1/chat/completions"


def get_ai_config() -> Dict[str, str]:
    provider = (os.getenv("AI_PROVIDER") or "groq").strip().lower()
    model = (os.getenv("AI_MODEL") or os.getenv("GROQ_MODEL") or DEFAULT_GROQ_MODEL).strip()
    vision_model = (os.getenv("AI_VISION_MODEL") or DEFAULT_VISION_MODEL).strip()
    return {
        "provider": provider,
        "model": model,
        "vision_model": vision_model,
    }


def normalize_error_message(status_code: int, payload: Optional[Dict[str, Any]] = None) -> str:
    if status_code == 401:
        return "AI service is temporarily unavailable. Please try again."
    if status_code == 429:
        return "AI service is rate-limited. Please try again in a few moments."
    if status_code >= 500:
        return "AI service is temporarily unavailable. Please try again."
    if status_code == 400:
        return "AI service is temporarily unavailable. Please try again."
    return "AI service is temporarily unavailable. Please try again."


def validate_image_data_url(image_data_url: str, max_bytes: int = 5 * 1024 * 1024) -> str:
    if not image_data_url or not image_data_url.startswith("data:image/"):
        raise ValueError("Invalid image payload.")

    header, encoded = image_data_url.split(",", 1)
    if ";base64" not in header:
        raise ValueError("Invalid image payload.")

    mime = header.split(":", 1)[1].split(";", 1)[0]
    allowed = {"image/jpeg", "image/png", "image/webp", "image/gif"}
    if mime not in allowed:
        raise ValueError("Unsupported image format.")

    try:
        image_bytes = base64.b64decode(encoded, validate=True)
    except Exception as exc:  # pragma: no cover - defensive validation
        raise ValueError("Invalid image payload.") from exc

    if len(image_bytes) > max_bytes:
        raise ValueError("Image file is too large.")

    return f"data:{mime};base64,{base64.b64encode(image_bytes).decode('ascii')}"


def call_chat_completion(
    messages: List[Dict[str, Any]],
    *,
    system_prompt: Optional[str] = None,
    model: Optional[str] = None,
    max_tokens: int = 800,
    temperature: float = 0.4,
    timeout: int = 30,
) -> Dict[str, Any]:
    config = get_ai_config()
    api_key = (os.getenv("GROQ_API_KEY") or "").strip()
    if not api_key:
        raise RuntimeError("AI service is temporarily unavailable. Please try again.")

    payload_messages = list(messages)
    if system_prompt and not any(msg.get("role") == "system" for msg in payload_messages):
        payload_messages.insert(0, {"role": "system", "content": system_prompt})

    payload = {
        "model": model or config["model"],
        "messages": payload_messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    response = requests.post(
        GROQ_CHAT_URL,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        json=payload,
        timeout=timeout,
    )

    try:
        data = response.json()
    except ValueError as exc:
        raise RuntimeError("AI service returned an invalid response. Please try again.") from exc

    if response.status_code >= 400:
        error_message = normalize_error_message(response.status_code, data)
        raise RuntimeError(error_message)

    if not isinstance(data, dict) or not data.get("choices"):
        raise RuntimeError("AI service returned an invalid response. Please try again.")

    return data


def call_vision_completion(
    prompt: str,
    *,
    image_data_url: Optional[str] = None,
    system_prompt: Optional[str] = None,
    temperature: float = 0.4,
    timeout: int = 30,
) -> Dict[str, Any]:
    config = get_ai_config()
    content: List[Dict[str, Any]] = [{"type": "text", "text": prompt}]
    if image_data_url:
        content.append({
            "type": "image_url",
            "image_url": {"url": image_data_url},
        })

    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": content})

    return call_chat_completion(
        messages,
        model=config["vision_model"],
        max_tokens=1000,
        temperature=temperature,
        timeout=timeout,
    )


def get_chat_system_prompt() -> str:
    return (
        "You are an Indian agriculture assistant for farmers. Answer in practical, farmer-friendly language. "
        "Support English, Hindi, and Marathi. Keep answers concise, helpful, and specific to crops, soil, irrigation, "
        "fertilizer, pest control, weather, and farm planning. For chemicals/pesticides, encourage following local "
        "agricultural authority guidance and the product label."
    )
