"""
LLM Provider for Groq API
Handles text generation using Groq's fast inference API
"""

from groq import Groq
from config import get_groq_api_key, get_groq_model

_client: Groq | None = None
_selected_model: str | None = None


def _get_client() -> Groq:
    """
    Initialize and return Groq client.
    
    Returns:
        client (Groq): Groq API client
    """
    global _client
    if _client is None:
        api_key = get_groq_api_key()
        if not api_key:
            raise ValueError(
                "GROQ_API_KEY environment variable not set. "
                "Please set your Groq API key."
            )
        _client = Groq(api_key=api_key)
    return _client


def list_models() -> list[str]:
    """
    Lists available Groq models.
    
    Returns:
        models (list[str]): List of available model names
    """
    # Groq available models for text generation
    return [
        "llama-3.1-70b-versatile",
        "llama-3.1-8b-instant",
        "mixtral-8x7b-32768",
        "gemma-7b-it",
    ]


def select_model(model: str) -> None:
    """
    Sets the model to use for all subsequent generate_text calls.
    
    Args:
        model (str): A Groq model name
    """
    global _selected_model
    _selected_model = model


def get_active_model() -> str | None:
    """
    Returns the currently selected model, or the default from config.
    
    Returns:
        model (str | None): Currently active model name
    """
    return _selected_model or get_groq_model()


def generate_text(prompt: str, model_name: str = None, max_tokens: int = 2048) -> str:
    """
    Generates text using Groq API.
    
    Args:
        prompt (str): User prompt
        model_name (str): Optional model name override
        max_tokens (int): Maximum tokens in response (default: 2048)
    
    Returns:
        response (str): Generated text
    """
    client = _get_client()
    model = model_name or get_active_model()
    
    if not model:
        model = get_groq_model()
    
    try:
        message = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            max_tokens=max_tokens,
            temperature=0.7,
        )
        return message.choices[0].message.content
    except Exception as e:
        raise RuntimeError(f"Groq API error: {str(e)}")
