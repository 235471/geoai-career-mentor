MODEL_KEYS = {
    "google": "GOOGLE_API_KEY",
    "groq": "GROQ_API_KEY",
}

# models available for free with quotas:
GOOGLE_MODELS = {
    "embedding": "gemini-embedding-001",
    "2.5-lite": "gemini-2.5-flash-lite",
    "2.5-flash": "gemini-2.5-flash",
    "3-flash": "gemini-3-flash-preview",
    "gm3-12b": "gemma-3-12b-it",
    "gm3-1b": "gemma-3-1b-it",
    "gm3-27b": "gemma-3-27b-it",
    "gm3-2b": "gemma-3-2b-it",
    "gm3-4b": "gemma-3-4b-it",
}

GROQ_MODELS = {
    "llama-3.3": "llama-3.3-70b-versatile",
    "gpt-oss-120": "openai/gpt-oss-120b",
    "qwen": "qwen/qwen3-32b",
    "llama-4": "meta-llama/llama-4-maverick-17b-128e-instruct",
}

ALL_MODELS = {
    "google": GOOGLE_MODELS,
    "groq": GROQ_MODELS,
}
