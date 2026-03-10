# 🤖 AI Agent Template

Ready-to-use template for creating AI agents with LangChain and LangGraph. Simple modular architecture that's easy to adapt to your needs.

## ✨ Features

- ✅ Modular architecture (easy to extend)
- ✅ Ready-made tools for the agent
- ✅ Conversation memory between sessions
- ✅ RAG system for knowledge base
- ✅ Detailed comments in Russian
- ✅ Ready to use out of the box

## 📁 Project Structure

```
├── config.py          # Agent configuration
├── tools.py           # Tools for the agent
├── agent.py           # Main agent class
├── main.py            # Interactive interface
├── knowledge.txt      # Knowledge base for RAG
├── .env.example       # Example environment variables file
└── requirements.txt   # Python dependencies
```

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone git@github.com:SoftwareMaestro16/ai-agent-template.git
cd ai-agent-template
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API key

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Open `.env` and add your API key:

```env
OPENAI_API_KEY=your_api_key_here
OPENROUTER_MODEL=openai/gpt-4o-mini
```

### 4. Get API key

1. Go to [OpenRouter](https://openrouter.ai/keys)
2. Sign up or log in
3. Create a new API key
4. Copy the key to `.env` file

### 5. Run the agent

```bash
python main.py
```

## 🎯 Available Models

In the `.env` file you can choose a model:

### Free models
- `openai/gpt-oss-120b:free` - free model ([details](https://openrouter.ai/openai/gpt-oss-120b:free/api))

### Paid models (require balance top-up)
- `openai/gpt-4o-mini` - fast and cheap (recommended)
- `openai/gpt-4o` - more powerful model
- `anthropic/claude-3.5-sonnet` - excellent reasoning capabilities
- `google/gemini-pro` - Google's model

Full list of models: [OpenRouter Models](https://openrouter.ai/models)

## 📚 Usage

### Basic example

```python
from agent import Agent

# Create agent
agent = Agent()

# Send message
response = agent.chat("What time is it?", thread_id="user_1")
print(response['answer'])
```

### Agent with memory

```python
from agent import Agent

agent = Agent(enable_memory=True)

# Conversation with context
thread_id = "user_123"
agent.chat("My name is Alice", thread_id=thread_id)
agent.chat("What's my name?", thread_id=thread_id)  # Remembers the name
```

### Custom agent

```python
from agent import Agent
from tools import calculate, get_weather

# Create agent with selected tools
agent = Agent(
    tools=[calculate, get_weather],
    system_prompt="You are a helpful math assistant",
    temperature=0.7
)

response = agent.chat("Calculate 15 * 23", thread_id="user_1")
```

## 🛠️ Available Tools

The agent has access to the following tools:

- `get_current_time()` - get current time and date
- `calculate()` - perform mathematical calculations
- `get_weather()` - get weather in a city
- `count_words()` - count words and characters in text
- `search_ton_knowledge()` - search TON knowledge base

## 🔍 RAG - Knowledge Base

The agent includes a RAG tool for searching information in the knowledge base.

### How it works

1. Information is stored in `knowledge.txt` file
2. When asked, the agent automatically searches for relevant information
3. The agent uses found information to answer

### Usage example

```python
from agent import Agent

agent = Agent()

# Agent automatically uses knowledge base
response = agent.chat("What is Tolk in TON?", thread_id="user_1")
print(response['answer'])
```

### Extending the knowledge base

Simply add new information to the `knowledge.txt` file. The agent will automatically use it when searching.

## ⚙️ Configuration

All settings are in `config.py`:

```python
class Config:
    # API settings
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_API_BASE = "https://openrouter.ai/api/v1"
    MODEL_NAME = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
    
    # Model parameters
    TEMPERATURE = 0.4  # 0.0-1.0 (higher = more creative)
    MAX_TOKENS = None  # None = no limit
    
    # System prompt
    SYSTEM_PROMPT = """..."""
```

## 🔧 Creating Your Own Tools

### Simple tool

```python
from langchain.tools import tool

@tool
def my_custom_tool(text: str) -> str:
    """Description of what the tool does."""
    # Your logic here
    return f"Processed: {text}"
```

### Adding to agent

1. Open `tools.py`
2. Create a function with `@tool` decorator
3. Add to `get_all_tools()` function:

```python
def get_all_tools():
    return [
        get_current_time,
        calculate,
        get_weather,
        count_words,
        search_ton_knowledge,
        my_custom_tool,  # <-- add here
    ]
```

## 📝 Model Parameters

### Temperature (0.0 - 2.0)
- `0.0` - deterministic, predictable answers
- `0.3-0.7` - balanced (recommended)
- `1.0+` - creative, diverse answers

### Max Tokens
- Limits response length
- `None` - no limit
- Examples: `500`, `1000`, `2000`

## 🧪 Interactive Mode

When running `python main.py`, available commands:

- `tools` - show available tools
- `log on/off` - enable/disable agent thinking logs
- `thread <id>` - change Thread ID (for different sessions)
- `quit` or `exit` - exit

## 📦 Dependencies

- `langchain` - framework for LLM applications
- `langchain-openai` - OpenAI API integration
- `langgraph` - graph agents with memory
- `python-dotenv` - environment variables
- `requests` - HTTP requests

## 💡 Tips

1. **For development**: use `openai/gpt-4o-mini` (fast and cheap)
2. **Free option**: use `openai/gpt-oss-120b:free`
3. **For production**: use `openai/gpt-4o` or `claude-3.5-sonnet`
4. **Memory**: Thread ID allows multiple independent conversations
5. **Knowledge base**: add task-specific information to `knowledge.txt`

## 🔒 Security

- ❗ Never commit `.env` file with real keys
- ✅ Use `.env.example` as template
- ✅ `.env` is already added to `.gitignore`

## 📄 License

MIT License - use freely in your projects.

## 🔗 Useful Links

- [LangChain Documentation](https://python.langchain.com/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [OpenRouter](https://openrouter.ai/)
- [OpenRouter Models](https://openrouter.ai/models)
- [Free GPT-OSS-120B Model](https://openrouter.ai/openai/gpt-oss-120b:free/api)

---

**Ready-to-use template for creating AI agents! 🚀**
