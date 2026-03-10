"""
УНИВЕРСАЛЬНЫЙ АГЕНТ
===================

Простой агент для общения. Вся логика интерфейса в main.py.

ИСПОЛЬЗОВАНИЕ:
    from agent import Agent
    
    agent = Agent()
    response = agent.chat("What time is it?", thread_id="user_123")
"""

from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
from config import Config
from tools import get_all_tools


class Agent:
    """Универсальный агент с tools и памятью."""
    
    def __init__(
        self,
        tools=None,
        system_prompt=None,
        temperature=None,
        enable_memory=True,
    ):
        """
        Инициализация агента.
        
        Args:
            tools: Список tools (если None, используются все)
            system_prompt: Системный промпт (если None, из config)
            temperature: Температура модели (если None, из config)
            enable_memory: Включить память разговора
        """
        Config.validate()
        
        self.enable_memory = enable_memory
        
        # Tools
        self.tools = tools if tools is not None else get_all_tools()
        
        # Model
        self.model = ChatOpenAI(
            model=Config.MODEL_NAME,
            openai_api_key=Config.OPENAI_API_KEY,
            openai_api_base=Config.OPENAI_API_BASE,
            temperature=temperature if temperature is not None else Config.TEMPERATURE,
            max_tokens=Config.MAX_TOKENS,
        )
        
        # Memory (MemorySaver хранит в оперативной памяти)
        self.checkpointer = MemorySaver() if enable_memory else None
        
        # System prompt
        self.system_prompt = system_prompt if system_prompt is not None else Config.SYSTEM_PROMPT
        
        # Create agent
        self.agent = create_agent(
            model=self.model,
            tools=self.tools,
            system_prompt=self.system_prompt,
            checkpointer=self.checkpointer,
        )
    
    def chat(self, message: str, thread_id: str = "default") -> dict:
        """
        Отправить сообщение агенту.
        
        Args:
            message: Сообщение пользователя
            thread_id: ID сессии для памяти (обязательно передавайте!)
        
        Returns:
            dict с ключами:
                - answer: финальный ответ агента
                - thinking: процесс мышления (список шагов)
        """
        # Конфигурация для памяти
        config = {"configurable": {"thread_id": thread_id}} if self.enable_memory else {}
        
        try:
            # Вызываем агента
            result = self.agent.invoke(
                {"messages": [{"role": "user", "content": message}]},
                config=config,
            )
            
            # Извлекаем процесс мышления
            thinking_steps = []
            if result and "messages" in result:
                thinking_steps = self._extract_thinking(result["messages"])
                
                # Финальный ответ
                last_message = result["messages"][-1]
                answer = last_message.content if hasattr(last_message, 'content') else str(last_message)
            else:
                answer = str(result)
            
            return {
                "answer": answer,
                "thinking": thinking_steps
            }
            
        except Exception as e:
            return {
                "answer": f"Error: {str(e)}",
                "thinking": [{"type": "error", "content": str(e)}]
            }
    
    def _extract_thinking(self, messages):
        """
        Извлекает процесс мышления из сообщений.
        Возвращает список шагов в понятном формате.
        """
        steps = []
        
        for msg in messages:
            msg_type = getattr(msg, 'type', 'unknown')
            
            # Сообщение пользователя
            if msg_type == 'human':
                steps.append({
                    "type": "user",
                    "content": msg.content
                })
            
            # Мышление агента
            elif msg_type == 'ai':
                # Проверяем использует ли tools
                if hasattr(msg, 'tool_calls') and msg.tool_calls:
                    for tc in msg.tool_calls:
                        steps.append({
                            "type": "tool_call",
                            "tool": tc.get('name', 'unknown'),
                            "args": tc.get('args', {})
                        })
                else:
                    # Финальный ответ
                    if msg.content:
                        steps.append({
                            "type": "answer",
                            "content": msg.content
                        })
            
            # Результат tool
            elif msg_type == 'tool':
                tool_name = getattr(msg, 'name', 'unknown')
                steps.append({
                    "type": "tool_result",
                    "tool": tool_name,
                    "result": msg.content
                })
        
        return steps
    
    def get_tools(self):
        """Получить список доступных tools"""
        return [
            {
                "name": tool.name,
                "description": tool.description
            }
            for tool in self.tools
        ]
