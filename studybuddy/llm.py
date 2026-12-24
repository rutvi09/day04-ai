import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def get_llm(temperature: float = 0.0) -> BaseChatModel:
    """Create a chat model using the provider configured in the project .env file."""
    load_dotenv(PROJECT_ROOT / ".env")
    provider = os.getenv("LLM_PROVIDER", "groq").strip().lower()

    if provider == "groq":
        api_key = os.getenv("GROQ_API_KEY")
        model = os.getenv("GROQ_LARGE_MODEL")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is missing. Add your key to a .env file in the project folder."
            )
        if not model:
            raise ValueError("GROQ_LARGE_MODEL is missing from the project .env file.")

        return ChatGroq(
            model=model,
            temperature=temperature,
            groq_api_key=api_key,
        )

    if provider == "ollama":
        model = os.getenv("OLLAMA_MODEL", "llama3.2")
        return ChatOllama(model=model, temperature=temperature)

    raise ValueError(
        f"Unsupported LLM_PROVIDER: {provider!r}. Choose 'groq' or 'ollama'."
    )
