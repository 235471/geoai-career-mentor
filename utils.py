import os
from dotenv import load_dotenv

from constants import GOOGLE_MODELS, GROQ_MODELS, MODEL_KEYS

load_dotenv()


def get_api_key(provider):
    if provider not in MODEL_KEYS:
        raise ValueError(
            f"Provider '{provider}' not supported. Use: {list(MODEL_KEYS.keys())}"
        )

    key = os.getenv(MODEL_KEYS[provider])
    if not key:
        raise EnvironmentError(
            f"API key for '{provider}' not found. "
            f"Set the environment variable '{MODEL_KEYS[provider]}' in your .env file"
        )
    return key


def validate_model_config(provider, config=None):
    if config is None:
        config = {}

    models_map, default_key = provider_map(provider)

    input_name = config.get("model")

    if not input_name:
        # Return the actual model ID for the default key
        return models_map[default_key]

    # Check if it's a known key
    if input_name in models_map:
        return models_map[input_name]

    # Check if it's a known value (model ID) - Optional but good for flexibility
    if input_name in models_map.values():
        return input_name

    raise ValueError(f"Model {input_name} not found in configuration for {provider}")


def provider_map(provider):
    if provider == "google":
        models_map = GOOGLE_MODELS
        default_key = "2.5-lite"
    elif provider == "groq":
        models_map = GROQ_MODELS
        default_key = "llama-3.3"
    else:
        raise ValueError(f"Unknown provider {provider}")

    return models_map, default_key
