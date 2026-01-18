from clients import get_gemini_chat, get_groq_chat
from prompts import GEO_MENTOR_PROMPT, AI_PROMPT_CONTEXTUALIZATION
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
import uuid

# Session store (in-memory)
store = {}


def get_chatbot_llm_client(provider: str, provider_config):
    if provider == "google":
        chat_client = get_gemini_chat(provider_config)
    elif provider == "groq":
        chat_client = get_groq_chat(provider_config)
    else:
        raise ValueError("Provider not supported")

    return chat_client


def get_chatbot_chain(llm_client):
    return GEO_MENTOR_PROMPT | llm_client | StrOutputParser()


def get_chatbot_context_chain(llm_client):
    return AI_PROMPT_CONTEXTUALIZATION | llm_client | StrOutputParser()


def get_session_history(session_id: str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]


def chatbot_chain(provider, config=None):
    try:
        client = get_chatbot_llm_client(provider, config or {})
    except ValueError as e:
        print(f"Error: {e}")
        return None

    bot_chain = get_chatbot_chain(client)
    context_chain = get_chatbot_context_chain(client)

    base_chain = RunnablePassthrough.assign(input=context_chain) | bot_chain

    return RunnableWithMessageHistory(
        base_chain,
        get_session_history,
        input_messages_key="input",
        history_messages_key="chat_history",
    )


def execute_chatbot_chain(provider="google", config=None):
    session_id = str(uuid.uuid4())
    return chatbot_chain(provider, config), session_id
