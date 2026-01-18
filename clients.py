from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from utils import validate_model_config
from utils import get_api_key

PROVIDERS = {
    "google": ChatGoogleGenerativeAI,
    "groq": ChatGroq,
}


def get_chat_client(provider, config=None):
    if config is None:
        config = {}

    config_copy = config.copy()

    model_name = validate_model_config(provider, config_copy)

    if "model" not in config_copy:
        config_copy["model"] = model_name

    if "temperature" not in config_copy:
        config_copy["temperature"] = 0.2

    config_copy["api_key"] = get_api_key(provider)

    client_class = PROVIDERS.get(provider)
    if not client_class:
        raise ValueError(
            f"Provider {provider} not supported. Available: {list(PROVIDERS.keys())}"
        )

    return client_class(**config_copy)


def get_gemini_chat(config=None):
    return get_chat_client("google", config)


def get_groq_chat(config=None):
    return get_chat_client("groq", config)
