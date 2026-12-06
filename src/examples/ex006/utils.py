
from dotenv import load_dotenv

from langchain_core.language_models import BaseChatModel
from langchain_nvidia_ai_endpoints import ChatNVIDIA

load_dotenv()

def load_llm() -> BaseChatModel:
    return ChatNVIDIA(model='nvidia/nemotron-3.5-lightning-30b-a3b')
