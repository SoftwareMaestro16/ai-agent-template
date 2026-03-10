# 🤖 AI Agent Template

Готовый шаблон для создания AI агентов с использованием LangChain и LangGraph. Простая модульная архитектура, которую легко адаптировать под свои задачи.

## ✨ Возможности

- ✅ Модульная архитектура (легко расширять)
- ✅ Готовые инструменты (tools) для агента
- ✅ Память разговора между сессиями
- ✅ RAG система для работы с базой знаний
- ✅ Подробные комментарии на русском
- ✅ Готов к использованию из коробки

## 📁 Структура проекта

```
├── config.py          # Конфигурация агента
├── tools.py           # Инструменты (tools) для агента
├── agent.py           # Главный класс агента
├── main.py            # Интерактивный интерфейс
├── knowledge.txt      # База знаний для RAG
├── .env.example       # Пример файла с переменными окружения
└── requirements.txt   # Зависимости Python
```

## 🚀 Быстрый старт

### 1. Клонируйте репозиторий

```bash
git clone git@github.com:SoftwareMaestro16/ai-agent-template.git
cd ai-agent-template
```

### 2. Установите зависимости

```bash
pip install -r requirements.txt
```

### 3. Настройте API ключ

Скопируйте `.env.example` в `.env`:

```bash
cp .env.example .env
```

Откройте `.env` и добавьте ваш API ключ:

```env
OPENAI_API_KEY=your_api_key_here
OPENROUTER_MODEL=openai/gpt-4o-mini
```

### 4. Получите API ключ

1. Перейдите на [OpenRouter](https://openrouter.ai/keys)
2. Зарегистрируйтесь или войдите
3. Создайте новый API ключ
4. Скопируйте ключ в `.env` файл

### 5. Запустите агента

```bash
python main.py
```

## 🎯 Доступные модели

В `.env` файле вы можете выбрать модель:

### Бесплатные модели
- `openai/gpt-oss-120b:free` - бесплатная модель ([подробнее](https://openrouter.ai/openai/gpt-oss-120b:free/api))

### Платные модели (требуют пополнения баланса)
- `openai/gpt-4o-mini` - быстрая и дешевая (рекомендуется)
- `openai/gpt-4o` - более мощная модель
- `anthropic/claude-3.5-sonnet` - отличные reasoning способности
- `google/gemini-pro` - модель от Google

Полный список моделей: [OpenRouter Models](https://openrouter.ai/models)

## 📚 Использование

### Базовый пример

```python
from agent import Agent

# Создаем агента
agent = Agent()

# Отправляем сообщение
response = agent.chat("Какое сейчас время?", thread_id="user_1")
print(response['answer'])
```

### Агент с памятью

```python
from agent import Agent

agent = Agent(enable_memory=True)

# Разговор с контекстом
thread_id = "user_123"
agent.chat("Меня зовут Алиса", thread_id=thread_id)
agent.chat("Как меня зовут?", thread_id=thread_id)  # Помнит имя
```

### Кастомный агент

```python
from agent import Agent
from tools import calculate, get_weather

# Создаем агента с выбранными инструментами
agent = Agent(
    tools=[calculate, get_weather],
    system_prompt="Ты полезный математический помощник",
    temperature=0.7
)

response = agent.chat("Вычисли 15 * 23", thread_id="user_1")
```

## 🛠️ Доступные инструменты (Tools)

Агент имеет доступ к следующим инструментам:

- `get_current_time()` - получить текущее время и дату
- `calculate()` - выполнить математические вычисления
- `get_weather()` - узнать погоду в городе
- `count_words()` - подсчитать слова и символы в тексте
- `search_ton_knowledge()` - поиск по базе знаний TON

## 🔍 RAG - База знаний

Агент включает RAG инструмент для поиска информации в базе знаний.

### Как это работает

1. Информация хранится в файле `knowledge.txt`
2. При вопросе агент автоматически ищет релевантную информацию
3. Агент использует найденную информацию для ответа

### Пример использования

```python
from agent import Agent

agent = Agent()

# Агент автоматически использует базу знаний
response = agent.chat("Что такое Tolk?", thread_id="user_1")
print(response['answer'])
```

### Расширение базы знаний

Просто добавьте новую информацию в файл `knowledge.txt`. Агент автоматически будет использовать её при поиске.

## ⚙️ Конфигурация

Все настройки находятся в `config.py`:

```python
class Config:
    # API настройки
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_API_BASE = "https://openrouter.ai/api/v1"
    MODEL_NAME = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
    
    # Параметры модели
    TEMPERATURE = 0.4  # 0.0-1.0 (выше = более креативно)
    MAX_TOKENS = None  # None = без ограничений
    
    # Системный промпт
    SYSTEM_PROMPT = """..."""
```

## 🔧 Создание своих инструментов

### Простой инструмент

```python
from langchain.tools import tool

@tool
def my_custom_tool(text: str) -> str:
    """Описание того, что делает инструмент."""
    # Ваша логика здесь
    return f"Обработано: {text}"
```

### Добавление в агента

1. Откройте `tools.py`
2. Создайте функцию с декоратором `@tool`
3. Добавьте в функцию `get_all_tools()`:

```python
def get_all_tools():
    return [
        get_current_time,
        calculate,
        get_weather,
        count_words,
        search_ton_knowledge,
        my_custom_tool,  # <-- добавьте сюда
    ]
```

## 📝 Параметры модели

### Temperature (0.0 - 2.0)
- `0.0` - детерминированные, предсказуемые ответы
- `0.3-0.7` - сбалансированные (рекомендуется)
- `1.0+` - креативные, разнообразные ответы

### Max Tokens
- Ограничивает длину ответа
- `None` - без ограничений
- Примеры: `500`, `1000`, `2000`

## 🧪 Интерактивный режим

При запуске `python main.py` доступны команды:

- `tools` - показать доступные инструменты
- `log on/off` - включить/выключить логи мышления агента
- `thread <id>` - сменить Thread ID (для разных сессий)
- `quit` или `exit` - выход

## 📦 Зависимости

- `langchain` - фреймворк для LLM приложений
- `langchain-openai` - интеграция с OpenAI API
- `langgraph` - граф-агенты с памятью
- `python-dotenv` - переменные окружения
- `requests` - HTTP запросы

## 💡 Советы

1. **Для разработки**: используйте `openai/gpt-4o-mini` (быстро и дешево)
2. **Бесплатно**: используйте `openai/gpt-oss-120b:free`
3. **Для продакшена**: используйте `openai/gpt-4o` или `claude-3.5-sonnet`
4. **Память**: Thread ID позволяет вести несколько независимых разговоров
5. **База знаний**: добавляйте в `knowledge.txt` информацию специфичную для вашей задачи

## 🔒 Безопасность

- ❗ Никогда не коммитьте `.env` файл с реальными ключами
- ✅ Используйте `.env.example` как шаблон
- ✅ `.env` уже добавлен в `.gitignore`

## 📄 Лицензия

MIT License - используйте свободно в своих проектах.

## 🔗 Полезные ссылки

- [LangChain Documentation](https://python.langchain.com/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [OpenRouter](https://openrouter.ai/)
- [OpenRouter Models](https://openrouter.ai/models)
- [Бесплатная модель GPT-OSS-120B](https://openrouter.ai/openai/gpt-oss-120b:free/api)

---

**Готовый шаблон для создания AI агентов! 🚀**
