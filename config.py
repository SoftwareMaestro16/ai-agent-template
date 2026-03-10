"""
КОНФИГУРАЦИЯ АГЕНТА
===================
Все настройки в одном месте
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Конфигурация агента"""
    
    # API настройки
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_API_BASE = "https://openrouter.ai/api/v1"
    MODEL_NAME = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
    
    # Параметры модели
    TEMPERATURE = 0.4  # 0.0-1.0 (выше = более креативно)
    MAX_TOKENS = None  # None = без ограничений
    
    # Системный промпт (инструкции для агента)
    SYSTEM_PROMPT = """You are a helpful AI assistant with access to various tools.

RULES:
- Use tools when needed to provide accurate information
- Be friendly, professional, and concise
- Always explain your reasoning when using tools
- If you don't know something, say so honestly
- IMPORTANT: When using search_ton_knowledge tool, ONLY provide information that is actually found in the knowledge base
- NEVER generate code examples or technical details that are not present in the search results
- If the knowledge base doesn't contain code examples or specific technical details, clearly state: "В базе знаний нет примеров кода по этой теме" or "К сожалению, в базе знаний нет такой информации"
- Do NOT make up or generate code examples when they are not in the knowledge base

Remember: You are here to help users efficiently."""
    
    # Логирование
    ENABLE_LOGGING = True  # Показывать процесс мышления агента
    
    @classmethod
    def validate(cls):
        """Проверка конфигурации"""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY not set in .env file")
        return True
