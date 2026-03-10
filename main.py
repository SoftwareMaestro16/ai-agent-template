from agent import Agent
from config import Config


def print_thinking(thinking_steps):
    """Показать процесс мышления агента"""
    if not thinking_steps:
        return
    
    print("\n" + "="*70)
    print("🧠 ПРОЦЕСС МЫШЛЕНИЯ АГЕНТА")
    print("="*70)
    
    for i, step in enumerate(thinking_steps, 1):
        step_type = step["type"]
        
        if step_type == "user":
            print(f"\n[{i}] 👤 Пользователь:")
            print(f"    {step['content']}")
        
        elif step_type == "tool_call":
            print(f"\n[{i}] 🤔 Агент решил использовать инструмент:")
            print(f"    🛠️  {step['tool']}")
            print(f"    📥 Аргументы: {step['args']}")
        
        elif step_type == "tool_result":
            print(f"\n[{i}] ⚙️  Результат инструмента '{step['tool']}':")
            result = step['result']
            if len(result) > 200:
                result = result[:200] + "..."
            print(f"    {result}")
        
        elif step_type == "answer":
            print(f"\n[{i}] 💬 Финальный ответ:")
            print(f"    {step['content']}")
    
    print("\n" + "="*70)


def show_tools(agent):
    """Показать доступные инструменты"""
    tools = agent.get_tools()
    print("\n" + "="*70)
    print("🛠️  ДОСТУПНЫЕ ИНСТРУМЕНТЫ")
    print("="*70)
    for i, tool in enumerate(tools, 1):
        print(f"\n{i}. {tool['name']}")
        print(f"   {tool['description']}")
    print("\n" + "="*70)


def main():
    """Главная функция"""
    
    # Проверяем конфигурацию
    try:
        Config.validate()
    except ValueError as e:
        print(f"❌ Ошибка конфигурации: {e}")
        print("\nУстановите OPENAI_API_KEY в .env файле")
        print("Получить ключ: https://openrouter.ai/keys")
        return
    
    print("\n" + "="*70)
    print("🤖 УНИВЕРСАЛЬНЫЙ АГЕНТ")
    print("="*70)
    
    # Создаем агента
    agent = Agent(enable_memory=True)
    
    print("\n✅ Агент готов к работе!")
    print(f"📦 Загружено инструментов: {len(agent.tools)}")
    print(f"🤖 Модель: {Config.MODEL_NAME}")
    print(f"🧠 Память: Включена")
    
    # Запрашиваем thread_id
    print("\n" + "="*70)
    print("💡 Thread ID - это ваш уникальный идентификатор для памяти")
    print("   Один ID = одна сессия разговора")
    print("="*70)
    
    thread_id = input("\nВведите ваш Thread ID (или Enter для 'user'): ").strip()
    if not thread_id:
        thread_id = "user"
    
    print(f"\n✅ Используется Thread ID: {thread_id}")
    
    # Настройки логирования
    show_thinking = True
    
    print("\n" + "="*70)
    print("🎮 ИНТЕРАКТИВНЫЙ РЕЖИМ")
    print("="*70)
    print("\nКоманды:")
    print("  'tools' - показать доступные инструменты")
    print("  'log on/off' - включить/выключить логи мышления")
    print("  'thread <id>' - сменить Thread ID")
    print("  'quit' или 'exit' - выход")
    print("="*70 + "\n")
    
    # Основной цикл
    while True:
        try:
            user_input = input(f"[{thread_id}] You: ").strip()
            
            if not user_input:
                continue
            
            # Команды
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 До свидания!")
                break
            
            if user_input.lower() == 'tools':
                show_tools(agent)
                continue
            
            if user_input.lower() == 'log on':
                show_thinking = True
                print("✅ Логи мышления включены\n")
                continue
            
            if user_input.lower() == 'log off':
                show_thinking = False
                print("✅ Логи мышления выключены\n")
                continue
            
            if user_input.lower().startswith('thread '):
                new_thread = user_input[7:].strip()
                if new_thread:
                    thread_id = new_thread
                    print(f"✅ Thread ID изменен на: {thread_id}\n")
                continue
            
            # Отправляем сообщение агенту
            result = agent.chat(user_input, thread_id=thread_id)
            
            # Показываем процесс мышления если включено
            if show_thinking and result["thinking"]:
                print_thinking(result["thinking"])
            
            # Показываем ответ
            print(f"\n🤖 Agent: {result['answer']}\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 До свидания!")
            break
        except Exception as e:
            print(f"\n❌ Ошибка: {e}\n")


if __name__ == "__main__":
    main()


# """
# MAIN - Запуск агента
# """

# from agent import Agent
# from config import Config


# def main():
#     # Проверка конфигурации
#     try:
#         Config.validate()
#     except ValueError as e:
#         print(f"❌ Ошибка: {e}")
#         print("Установите OPENAI_API_KEY в .env файле")
#         return
    
#     # Создаем агента
#     agent = Agent()
    
#     # Запрашиваем thread_id
#     thread_id = input("Введите ваш ID (или Enter для 'user'): ").strip() or "user"
    
#     print(f"\n🤖 Агент готов. Thread ID: {thread_id}")
#     print("Команды: 'quit' - выход\n")
    
#     # Цикл общения
#     while True:
#         try:
#             user_input = input("You: ").strip()
            
#             if not user_input:
#                 continue
            
#             if user_input.lower() in ['quit', 'exit', 'q']:
#                 print("👋 До свидания!")
#                 break
            
#             # Общение с агентом
#             result = agent.chat(user_input, thread_id=thread_id)
#             print(f"\nAgent: {result['answer']}\n")
            
#         except KeyboardInterrupt:
#             print("\n👋 До свидания!")
#             break
#         except Exception as e:
#             print(f"❌ Ошибка: {e}\n")


# if __name__ == "__main__":
#     main()
